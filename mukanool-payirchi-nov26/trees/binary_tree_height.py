class TreeNode:
    def __init__(self, val:int):
        self.val = val
        self.left = None
        self.right = None


def inorder(head: TreeNode):

    if not head:
        return
    else:
        inorder(head.left)
        print(head.val)
        inorder(head.right)


def print_levels(head: TreeNode):

    if not head:
        return
    else:
        curr_level = []
        curr_level.append(head)

        while curr_level:
            display_str = ""
            next_level = []
            for node in curr_level:
                display_str = display_str + str(node.val) + ", "

                if node.left:
                    next_level.append(node.left)

                if node.right:
                    next_level.append(node.right)

            # mistake made, you forgot about the upper while loop
            # you had put both of the below inside the inner for loop
            curr_level = next_level
            print(display_str)


def find_height(head: TreeNode) -> int:
    """
    Find the height of any binary tree - not BST specifically
    :param head:
    :return:
    """

    if head:
        return 1 + max(find_height(head.left), find_height(head.right))
    else:
        return 0


def insert_bst(head: TreeNode, node: TreeNode):
    """
    Insert a node into a binary search tree

    :param head:
    :param node:
    :return:
    """

    if not head:
        return
    else:
        if node.val <= head.val:
            if head.left:
                insert_bst(head.left, node)
            else:
                head.left = node
        else:
            if head.right:
                insert_bst(head.right, node)
            else:
                head.right = node


if __name__ == "__main__":

    head = TreeNode(5)
    insert_bst(head, TreeNode(6))
    insert_bst(head, TreeNode(4))
    print(find_height(head))
    insert_bst(head, TreeNode(2))
    insert_bst(head, TreeNode(3))
    insert_bst(head, TreeNode(1))
    print(find_height(head))
    print("==============")
    inorder(head)
    print("==============")
    print_levels(head)

