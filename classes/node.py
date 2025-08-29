from Produtos import Produto
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    def __str__(self):
        return f"{self.value}"
    
class LinkedList:
    def __init__(self):
        self.first_node = None
    
    def add(self, value):
        if not isinstance(value, Produto):
            raise ValueError("Only Produto instances can be added to the list.")

        new_node = Node(value)
        if self.first_node is None or value.nome.lower() < self.first_node.value.nome.lower():
            new_node.next = self.first_node
            self.first_node = new_node
        else:
            current = self.first_node
            while current.next and current.next.value.nome.lower() < value.nome.lower():
                current = current.next
            new_node.next = current.next
            current.next = new_node

    def remove(self, value):
        current = self.first_node
        anterior = None

        while current:
            if current.value.nome == value.nome:
                if anterior is None:
                    self.first_node = current.next
                else:
                    anterior.next = current.next
                return
            anterior = current
            current = current.next
    
    def __str__(self):
        valores = []
        current = self.first_node
        while current:
            valores.append(str(current.value))
            current = current.next
        return " -> ".join(valores)
LinkedList = LinkedList()
LinkedList.add(Produto("Amora", 10.0))
LinkedList.add(Produto("Banana", 20.0))

print(LinkedList)

print("\n")