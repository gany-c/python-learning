"""
Atlassian coding round - Sep 9 2026

Very simple problem with 2 stages of sorting..
The user is represented by a vector of 0s, 1s
Each value of the vector is a coupon, it was either used or not used

1. Task 1: Given one target user and list of  other users - pick the top 5 similar users
The similarity function is Euclidean distance, it is provided as part of the question.
2. Task 2: Once you have identified the top 5 users, now based on these users recommend unused coupons
This function is also given

Recommendation score for coupon = Sum across top 5 users ( user similarity score * 1 or 0 for that column/coupon)

1. Mistakes made - both sorting you did in ascending instead of descending
2. Interviewer recommended HeapQ as the priority queue - you have to heapify, remove and heapify after each remove. (5 times)
Instead you took the first 5 elements of the array, worse you did it from the back for descending sort

Dependency on Google

1. Priority Q
2. Custom sorting
3. Class definition
"""
