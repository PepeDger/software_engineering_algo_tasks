class DoubleConnectedNode:
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev


def solution(node: DoubleConnectedNode) -> DoubleConnectedNode:
    """
    Разворачивает двусвязный список.

    Args:
        node: Голова исходного списка (не None).

    Returns:
        Новая голова развёрнутого списка.
    """
    current = node
    prev_node = None

    while current is not None:
        next_node = current.next

        # Меняем стрелки: next → назад, prev → вперёд
        current.next = prev_node
        current.prev = next_node

        prev_node = current
        current = next_node

    return prev_node