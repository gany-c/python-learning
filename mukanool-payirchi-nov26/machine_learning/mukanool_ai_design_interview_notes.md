# Mukanool AI-Guided Design Interview Notes

* **Interview question:** Design a natural-language restaurant recommendation system (e.g., *"I want to eat something, I'm watching my weight, find me a good restaurant"*).

* **Clarification & Scope:** Confirmed the system is strictly for restaurants (not a general multi-domain assistant like Alexa); briefly referenced Alexa's `Pryon client -> ASR -> NLP -> domain teams` pipeline before focusing back on the problem.

* **Proposed 3-Layer Architecture:**

  * **Layer 1 – Translator (LLM/SLM):** Converts natural language into structured search requests. Planned to calibrate a large LLM with human feedback, distill/compare it against smaller LLMs, and deploy the small LLMs across a load-balanced server farm (well-received by the interviewer).

  * **Layer 2 – Search / Candidate Generation (\~2,000 matches):** Proposed a classical, non-ML search index over restaurant features (cuisine, reviews, ratings, keywords, dishes), informed by user clickstreams.

  * **Layer 3 – Re-Ranking (Top 5):** Organizes the retrieved candidates down to the final top 5 results.

## Post-Interview Review

### Layer 1 – Is the translator solution okay?

* **Yes — strong overall design.** Using a large LLM as a calibrated teacher (validated against human labels) and distilling into smaller, load-balanced LLMs for serving is a textbook production pattern for balancing quality, cost, and latency.

* **What to tighten up:** Add explicit **structured output / JSON schema validation** (e.g., extracting hard filters like geo-radius, open-now, price, dietary tags separately from the semantic query), a **deterministic fallback** when parsing fails or times out, and a clear **latency budget** (since Layer 1 sits on the critical path before retrieval). Keep the clean natural-language query alongside structured filters so Layer 2 can handle nuanced intent like *"watching my weight."*

### Layer 2 – Non-ML search index vs. Semantic search vs. Two-tower retrieval

* **Short description of each approach:**

  1. **Non-ML / Lexical search (BM25 + Inverted Index):** Ranks restaurants by exact or near-exact token overlap (term frequency, inverse document frequency, length normalization) combined with structured metadata filters like geo-radius, open-now, and price.

  2. **Semantic search (Off-the-shelf Dense Vector Search):** Uses a pretrained text embedding model to encode both the query and restaurant text (descriptions, menus, reviews) into the same vector space, then retrieves the closest matches via Approximate Nearest Neighbor (ANN) search (e.g., HNSW).

  3. **Two-tower retrieval (Learned Bi-Encoder):** Uses two separate neural networks—a *query/user tower* (query text + user/location/time context) and an *item tower* (restaurant metadata, menus, reviews, ratings, nutritional/tag proxies)—trained end-to-end on interaction data to project both into a shared embedding space for ANN retrieval.

* **Pros & cons:**

  * **Non-ML / Lexical search (BM25):**

    * *Pros:* Fast, low CPU-native infra cost, highly interpretable, exact-match reliability for restaurant names/dishes, handles hard filters cleanly, and zero cold-start delay.

    * *Cons:* Vocabulary mismatch—misses paraphrases and vague intent like *"watching my weight"* if menus don't literally say `"low-calorie"` or `"diet"`.

  * **Semantic search (Pretrained Embeddings):**

    * *Pros:* Captures synonyms, paraphrases, and natural-language intent out of the box without needing click/conversion training data.

    * *Cons:* Higher infra/compute cost (vector DB + embedding inference), sensitive to sparse restaurant descriptions, can miss exact dish/restaurant names, and doesn't natively incorporate user personalization, location, or clickstream behavior.

  * **Two-tower retrieval (Learned Bi-Encoder):**

    * *Pros:* Combines semantic understanding with personalization and business/behavioral signals (clicks, orders, context) while keeping online serving fast (restaurant vectors are precomputed offline). Ideal fit for *candidate generation* (not re-ranking).

    * *Cons:* Requires substantial training data and pipeline complexity, cannot model fine-grained cross-attention between query tokens and restaurant tokens, and needs careful negative sampling to avoid popularity bias. *(In production, a **hybrid** of BM25 + dense/two-tower ANN fused via Reciprocal Rank Fusion is the standard choice.)*

* **How to train the two-tower component:**

  * **Inputs:** *Query tower* encodes the query text, extracted intent, user context (location, time, past orders/clicks). *Item tower* encodes restaurant metadata, cuisines, menu items, review summaries, ratings, and nutritional/tag proxies.

  * **Positive & negative pairs:** Train on `(query/context, restaurant)` pairs with positive signals (clicks, reservations, orders, high dwell time) reconstructed at event time. For negatives, combine **in-batch negatives** (fast via matrix multiplication), **popularity/exposure-aware sampling** (to curb popularity bias), and **hard negatives** (e.g., impressions users skipped or near-miss restaurants that matched cuisine but violated the *"healthy"* intent).

  * **Objective & evaluation:** Use a contrastive loss (e.g., softmax/InfoNCE with temperature scaling) over dot-product or cosine similarity. Evaluate offline on **Recall@K** against the full catalog (separating exact vector recall from ANN index recall).

### Layer 3 – What models should we use for re-ranking?

Because re-ranking only scores hundreds to \~2,000 candidates, you can afford **joint/cross features** between the query, user, and restaurant that a two-tower model cannot compute. Three standard options:

1. **GBDT / Learning-to-Rank (e.g., LambdaMART):** Strong, interpretable baseline over tabular features (distance, rating, price fit, historical CTR, dietary-tag overlap, BM25 score, two-tower cosine score).

2. **Deep Ranking Networks (e.g., DLRM / DCN-style multi-task models):** Industry workhorse at Mukanool scale when you want to optimize multiple objectives jointly (click, save, order, completion) while learning dense user–item–context interactions.

3. **Cross-Encoders (Transformer / lightweight rerankers):** Feed `(query + restaurant text/menu)` jointly into a small transformer so tokens cross-attend directly—great for fine-grained semantic matching on *"watching my weight"*—usually reserved for the final stage (e.g., top 50–100 down to top 5) to stay within latency budgets.