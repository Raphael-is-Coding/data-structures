class DoubleNode:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


class DoubleLinkedList:
    def __init__(self):
        self.head = None


    def basa_ekle(self, data):
        new_node = DoubleNode(data)
        new_node.next = self.head

        if self.head:
            self.head.prev = new_node

        self.head = new_node

    def sona_ekle(self, data):
        new_node = DoubleNode(data)
        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def araya_ekle(self,aranan, data):
        if self.head is None:
            return
        temp = self.head

        while temp.value != aranan:
            temp = temp.next

        if temp is None:
            return

        new_node = DoubleNode(data)
        new_node.next = temp.next
        new_node.prev = temp
        temp.next = new_node

        if new_node.next is not None:
            new_node.next.prev = new_node

    def eleman_ara(self, ara):
        if self.head is None:
            return
        temp = self.head

        while temp.value != ara:
            temp = temp.next

        if temp.value == ara:
            print("Bulundu", ara)
            return True


    def gez(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def ters_Gez(self):
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        while temp is not None:
                print(temp.value)
                temp = temp.prev


    def display(self):
        current = self.head
        while current:
            print(current.value)
            current = current.next


liste = DoubleLinkedList()
liste.basa_ekle(3)
liste.basa_ekle(2)
liste.basa_ekle(1)
liste.display()
print("#"*30)

liste.araya_ekle(2,10)
liste.display()

print("#"*30)
liste.eleman_ara(10)

print("#"*30)
liste.gez()

print("#"*30)

liste.ters_Gez()





 ## ÖDEV RASTGELE BİR NODU SEÇİP ARASINA EKLEYEN BİR KOD YAZ AMAÇ RANDOM FONKSİYONUNU ÖĞRENMEK
 ## Birde istediğim indexten sonrasına ekleme yapan bir kod yaz
 ## Birde belirli bir süre bekledikten sonra ekleme yapan kod yaz amaç time kütüphanesini öğrenmek
