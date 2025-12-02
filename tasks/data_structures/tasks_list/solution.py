class Node:
    def __init__(self, value, next_item=None):
        self.value = value
        self.next_item = next_item


def solution(node: Node):
    """Функция печатет элементы односвязного списка, по 1 элементу на строку"""
    current = node
    while current is not None:
        print(current.value)
        current = current.next_item