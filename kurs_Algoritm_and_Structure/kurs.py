import os
import re
from datetime import datetime


class Client:
    """Класс для хранения данных о клиенте."""
    def __init__(self, license_num, full_name, passport, address):
        self.license_num = license_num      
        self.full_name = full_name          
        self.passport = passport            
        self.address = address              
    def __repr__(self):
        return f"<Клиент {self.license_num}: {self.full_name}>"

    def display(self):
        """Возвращает строку с подробной информацией о клиенте."""
        return (f"  Номер ВУ: {self.license_num}\n"
                f"  ФИО: {self.full_name}\n"
                f"  Паспорт: {self.passport}\n"
                f"  Адрес: {self.address}")


class Car:
    """Класс для хранения данных об автомобиле."""
    def __init__(self, plate, brand, color, year, available=True):
        self.plate = plate                  
        self.brand = brand                  
        self.color = color                  
        self.year = year                    
        self.available = available          

    def __repr__(self):
        return f"<Авто {self.plate}: {self.brand}>"

    def display(self):
        """Возвращает строку с подробной информацией об автомобиле."""
        status = "Доступен" if self.available else "Занят / В ремонте"
        return (f"  Госномер: {self.plate}\n"
                f"  Марка: {self.brand}\n"
                f"  Цвет: {self.color}\n"
                f"  Год: {self.year}\n"
                f"  Статус: {status}")


class Rental:
    """Класс для хранения записи об аренде."""
    def __init__(self, license_num, car_plate, issue_date, return_date=None):
        self.license_num = license_num      
        self.car_plate = car_plate          
        self.issue_date = issue_date        
        self.return_date = return_date      

    def __repr__(self):
        return f"<Аренда {self.car_plate} -> {self.license_num}>"

    def display(self):
        """Возвращает строку с информацией об аренде."""
        ret = self.return_date if self.return_date else "Не возвращён"
        return (f"  Номер ВУ: {self.license_num}\n"
                f"  Госномер: {self.car_plate}\n"
                f"  Дата выдачи: {self.issue_date}\n"
                f"  Дата возврата: {ret}")



class AVLNode:
    """Узел АВЛ-дерева."""
    def __init__(self, key, data):
        self.key = key          
        self.data = data        
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """АВЛ-дерево для хранения клиентов (сбалансированное по высоте)."""
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node else 0

    def _update_height(self, node):
        node.height = max(self._height(node.left), self._height(node.right)) + 1

    def _balance_factor(self, node):
        return self._height(node.left) - self._height(node.right) if node else 0

    def _rotate_right(self, y):
        """Малый правый поворот."""
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x):
        """Малый левый поворот."""
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self._update_height(x)
        self._update_height(y)
        return y

    def _balance(self, node):
        """Балансировка узла."""
        bf = self._balance_factor(node)
        if bf > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if bf < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def insert(self, key, data):
        """Публичный метод вставки."""
        self.root = self._insert(self.root, key, data)

    def _insert(self, node, key, data):
        """Рекурсивная вставка с балансировкой."""
        if not node:
            return AVLNode(key, data)
        if key < node.key:
            node.left = self._insert(node.left, key, data)
        elif key > node.key:
            node.right = self._insert(node.right, key, data)
        else:
            node.data = data
            return node

        self._update_height(node)
        return self._balance(node)

    def search(self, key):
        """Поиск клиента по ключу (номеру ВУ)."""
        return self._search(self.root, key)

    def _search(self, node, key):
        if not node or node.key == key:
            return node.data if node else None
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def _find_min(self, node):
        """Поиск узла с минимальным ключом в поддереве."""
        while node.left:
            node = node.left
        return node

    def delete(self, key):
        """Удаление клиента по ключу."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left or not node.right:
                temp = node.left if node.left else node.right
                return temp
            else:
                temp = self._find_min(node.right)
                node.key = temp.key
                node.data = temp.data
                node.right = self._delete(node.right, temp.key)

        self._update_height(node)
        return self._balance(node)

    def _postorder_search(self, node, substring, results):
        """
        Обратный обход (post-order): левое, правое, корень.
        Выполняет прямой поиск подстроки в ФИО и адресе.
        """
        if node:
            self._postorder_search(node.left, substring, results)
            self._postorder_search(node.right, substring, results)
            data = node.data
            if (substring.lower() in data.full_name.lower() or
                substring.lower() in data.address.lower()):
                results.append(data)

    def search_by_substring(self, substring):
        """Поиск клиентов по подстроке в ФИО или адресе (обратный обход)."""
        results = []
        self._postorder_search(self.root, substring, results)
        return results

    def inorder_collect(self, node, result):
        """Сбор всех узлов в порядке возрастания (для печати)."""
        if node:
            self.inorder_collect(node.left, result)
            result.append(node.data)
            self.inorder_collect(node.right, result)

    def print_all(self):
        """Вывод всех клиентов в порядке возрастания ключа."""
        result = []
        self.inorder_collect(self.root, result)
        if not result:
            print("  Список клиентов пуст.")
        else:
            for client in result:
                print(client.display())
                print("-" * 30)



class HashTable:
    """Хеш-таблица с закрытым хешированием и линейным опробованием."""
    def __init__(self, size=20):
        self.size = size
        self.table = [None] * size

    def _hash(self, key):
        """Простая хеш-функция: сумма кодов символов по модулю размера."""
        return sum(ord(ch) for ch in key) % self.size

    def insert(self, key, data):
        """Вставка автомобиля. Возвращает True при успехе."""
        index = self._hash(key)
        for i in range(self.size):
            probe = (index + i) % self.size
            if self.table[probe] is None or self.table[probe] == 'DEL':
                self.table[probe] = (key, data)
                return True
        print("  Ошибка: Хеш-таблица переполнена.")
        return False

    def get(self, key):
        """Поиск автомобиля по ключу."""
        index = self._hash(key)
        for i in range(self.size):
            probe = (index + i) % self.size
            if self.table[probe] is None:
                return None  
            if self.table[probe] != 'DEL' and self.table[probe][0] == key:
                return self.table[probe][1]
        return None

    def delete(self, key):
        """Удаление автомобиля (помечаем как DEL)."""
        index = self._hash(key)
        for i in range(self.size):
            probe = (index + i) % self.size
            if self.table[probe] is None:
                return False
            if self.table[probe] != 'DEL' and self.table[probe][0] == key:
                self.table[probe] = 'DEL'
                return True
        return False

    def print_all(self):
        """Вывод всех автомобилей, которые есть в таблице."""
        found = False
        for i, cell in enumerate(self.table):
            if cell and cell != 'DEL':
                print(f"Ячейка {i}:")
                print(cell[1].display())
                print("-" * 30)
                found = True
        if not found:
            print("  Таблица автомобилей пуста.")

    def get_all_cars(self):
        """Возвращает список всех автомобилей (для внешнего использования)."""
        cars = []
        for cell in self.table:
            if cell and cell != 'DEL':
                cars.append(cell[1])
        return cars



class RentalNode:
    """Узел циклического однонаправленного списка аренды."""
    def __init__(self, data):
        self.data = data      
        self.next = None


class CyclicLinkedList:
    """Циклический однонаправленный список для хранения аренды."""
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def insert_sorted(self, data):
        """
        Вставка с сохранением упорядоченности по госномеру.
        Список всегда остаётся отсортированным по car_plate.
        """
        new_node = RentalNode(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        if data.car_plate < self.head.data.car_plate:
            last = self.head
            while last.next != self.head:
                last = last.next
            last.next = new_node
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head
        while current.next != self.head and current.next.data.car_plate < data.car_plate:
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def delete_by_keys(self, license_num, car_plate):
        """
        Удаление записи об аренде по номеру ВУ и госномеру (возврат машины).
        Возвращает удалённый узел или None.
        """
        if self.head is None:
            return None

        current = self.head
        prev = None
        while True:
            if (current.data.license_num == license_num and
                current.data.car_plate == car_plate):
                if prev is None:
                    if current.next == self.head:
                        self.head = None
                    else:
                        last = self.head
                        while last.next != self.head:
                            last = last.next
                        self.head = current.next
                        last.next = self.head
                else:
                    prev.next = current.next
                return current.data
            prev = current
            current = current.next
            if current == self.head:
                break
        return None

    def search_by_car(self, car_plate):
        """Поиск аренды по госномеру (возвращает список записей)."""
        if self.head is None:
            return []
        result = []
        current = self.head
        while True:
            if current.data.car_plate == car_plate:
                result.append(current.data)
            current = current.next
            if current == self.head:
                break
        return result

    def search_by_client(self, license_num):
        """Поиск аренды по номеру ВУ."""
        if self.head is None:
            return []
        result = []
        current = self.head
        while True:
            if current.data.license_num == license_num:
                result.append(current.data)
            current = current.next
            if current == self.head:
                break
        return result

    def print_all(self):
        """Вывод всех записей аренды."""
        if self.head is None:
            print("  Журнал аренды пуст.")
            return
        current = self.head
        i = 1
        while True:
            print(f"Запись #{i}:")
            print(current.data.display())
            print("-" * 30)
            current = current.next
            i += 1
            if current == self.head:
                break

    def collect_all(self):
        """Собрать все элементы в обычный список (для сортировки)."""
        if self.head is None:
            return []
        result = []
        current = self.head
        while True:
            result.append(current.data)
            current = current.next
            if current == self.head:
                break
        return result

    def rebuild_from_list(self, items):
        """Перестроить список из отсортированного списка элементов."""
        if not items:
            self.head = None
            return
        nodes = [RentalNode(data) for data in items]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i+1]
        nodes[-1].next = nodes[0]
        self.head = nodes[0]

    def sort_by_distribution(self):
        """
        Сортировка распределением (bucket sort) по госномеру.
        Учитываем, что госномер имеет формат БУКВАЦИФРАЦИФРАЦИФРАБУКВАБУКВА
        Для простоты используем первую букву как корзину.
        """
        if self.head is None or self.head.next == self.head:
            return  

        items = self.collect_all()

        letters = set(item.car_plate[0] for item in items)


        buckets = {letter: [] for letter in letters}

        for item in items:
            first_char = item.car_plate[0]
            buckets[first_char].append(item)

        for letter in buckets:
            bucket = buckets[letter]
            for i in range(1, len(bucket)):
                key_item = bucket[i]
                j = i - 1
                while j >= 0 and bucket[j].car_plate > key_item.car_plate:
                    bucket[j+1] = bucket[j]
                    j -= 1
                bucket[j+1] = key_item

        sorted_items = []
        for letter in sorted(buckets.keys()):
            sorted_items.extend(buckets[letter])

        self.rebuild_from_list(sorted_items)



def clear_screen():
    """Очистка экрана (работает в Windows и Linux/Mac)."""
    os.system('cls' if os.name == 'nt' else 'clear')


def input_date(prompt):
    """Ввод даты в формате ГГГГ-ММ-ДД с проверкой."""
    while True:
        s = input(prompt)
        if re.match(r'\d{4}-\d{2}-\d{2}', s):
            try:
                datetime.strptime(s, '%Y-%m-%d')
                return s
            except ValueError:
                print("  Неверная дата. Используйте формат ГГГГ-ММ-ДД.")
        else:
            print("  Неверный формат. Используйте ГГГГ-ММ-ДД.")


def main():
    clients_db = AVLTree()
    cars_db = HashTable()
    rentals_db = CyclicLinkedList()

    clients_db.insert("77АА123456", Client("77АА123456", "Иванов Иван Иванович", "4000 123456", "ул. Ленина, д.1"))
    clients_db.insert("77АА654321", Client("77АА654321", "Петров Петр Петрович", "4000 654321", "пр. Мира, д.5"))
    clients_db.insert("78ВВ112233", Client("78ВВ112233", "Сидорова Анна Сергеевна", "4001 112233", "ул. Гагарина, д.10"))

    cars_db.insert("А123ВС777", Car("А123ВС777", "Toyota Camry", "Серебристый", 2020))
    cars_db.insert("М456НК177", Car("М456НК177", "Hyundai Solaris", "Белый", 2021))
    cars_db.insert("К789РТ199", Car("К789РТ199", "Kia Rio", "Чёрный", 2022))

    rentals_db.insert_sorted(Rental("77АА123456", "А123ВС777", "2025-02-01"))
    rentals_db.insert_sorted(Rental("78ВВ112233", "М456НК177", "2025-02-02", "2025-02-10"))
    rentals_db.insert_sorted(Rental("77АА654321", "К789РТ199", "2025-02-05"))

    while True:
        clear_screen()
        print("=" * 50)
        print("     ИНФОРМАЦИОННАЯ СИСТЕМА АВТОПРОКАТА")
        print("=" * 50)
        print("1. Работа с клиентами")
        print("2. Работа с автомобилями")
        print("3. Работа с арендой")
        print("0. Выход")
        choice = input("Выберите пункт меню: ")

        if choice == '1':
            while True:
                clear_screen()
                print("--- РАБОТА С КЛИЕНТАМИ ---")
                print("1. Регистрация нового клиента")
                print("2. Удаление данных о клиенте")
                print("3. Просмотр всех клиентов")
                print("4. Поиск клиента по номеру ВУ")
                print("5. Поиск клиента по фрагменту ФИО/адреса")
                print("0. Назад в главное меню")
                sub = input("Ваш выбор: ")

                if sub == '0':
                    break
                elif sub == '1':
                    print("\n--- Регистрация нового клиента ---")
                    lic = input("Номер ВУ (формат 99АА999999): ")
                    if clients_db.search(lic):
                        print("  Клиент с таким номером уже существует!")
                        input("Нажмите Enter...")
                        continue
                    fio = input("ФИО: ")
                    pas = input("Паспортные данные: ")
                    addr = input("Адрес: ")
                    clients_db.insert(lic, Client(lic, fio, pas, addr))
                    print("  Клиент успешно зарегистрирован.")
                    input("Нажмите Enter...")
                elif sub == '2':
                    print("\n--- Удаление клиента ---")
                    lic = input("Введите номер ВУ клиента для удаления: ")
                    active = rentals_db.search_by_client(lic)
                    active = [r for r in active if r.return_date is None]
                    if active:
                        print("  Невозможно удалить: у клиента есть невозвращённые автомобили!")
                        for a in active:
                            print(f"  - {a.car_plate} (выдан {a.issue_date})")
                    else:
                        if clients_db.search(lic):
                            clients_db.delete(lic)
                            print("  Клиент удалён.")
                        else:
                            print("  Клиент не найден.")
                    input("Нажмите Enter...")
                elif sub == '3':
                    print("\n--- Список всех клиентов ---")
                    clients_db.print_all()
                    input("Нажмите Enter...")
                elif sub == '4':
                    print("\n--- Поиск клиента по номеру ВУ ---")
                    lic = input("Введите номер ВУ: ")
                    client = clients_db.search(lic)
                    if client:
                        print(client.display())
                        rentals = rentals_db.search_by_client(lic)
                        if rentals:
                            print("  Записи об аренде:")
                            for r in rentals:
                                print(f"    {r.car_plate} | Выдан: {r.issue_date} | Возврат: {r.return_date or 'не возвращён'}")
                        else:
                            print("  Нет записей об аренде.")
                    else:
                        print("  Клиент не найден.")
                    input("Нажмите Enter...")
                elif sub == '5':
                    print("\n--- Поиск клиента по фрагменту (ФИО или адрес) ---")
                    frag = input("Введите фрагмент для поиска: ")
                    results = clients_db.search_by_substring(frag)
                    if results:
                        print(f"Найдено клиентов: {len(results)}")
                        for cl in results:
                            print(cl.display())
                            print("-" * 20)
                    else:
                        print("  Ничего не найдено.")
                    input("Нажмите Enter...")

        elif choice == '2':
            while True:
                clear_screen()
                print("--- РАБОТА С АВТОМОБИЛЯМИ ---")
                print("1. Добавление нового автомобиля")
                print("2. Удаление сведений об автомобиле")
                print("3. Просмотр всех автомобилей")
                print("4. Поиск автомобиля по госномеру")
                print("5. Поиск автомобиля по марке")
                print("6. Отправить автомобиль в ремонт / Вернуть из ремонта")
                print("0. Назад в главное меню")
                sub = input("Ваш выбор: ")

                if sub == '0':
                    break
                elif sub == '1':
                    print("\n--- Добавление нового автомобиля ---")
                    plate = input("Госномер (формат A999AA99): ").upper()
                    if cars_db.get(plate):
                        print("  Автомобиль с таким номером уже существует!")
                        input("Нажмите Enter...")
                        continue
                    brand = input("Марка: ")
                    color = input("Цвет: ")
                    year = input("Год выпуска: ")
                    try:
                        year = int(year)
                    except:
                        year = 2000
                    cars_db.insert(plate, Car(plate, brand, color, year, True))
                    print("  Автомобиль добавлен.")
                    input("Нажмите Enter...")
                elif sub == '2':
                    print("\n--- Удаление автомобиля ---")
                    plate = input("Введите госномер: ").upper()
                    active = rentals_db.search_by_car(plate)
                    active = [r for r in active if r.return_date is None]
                    if active:
                        print("  Невозможно удалить: автомобиль сейчас в аренде!")
                        for a in active:
                            print(f"  - Выдан {a.license_num} ({a.issue_date})")
                    else:
                        if cars_db.delete(plate):
                            print("  Автомобиль удалён из базы.")
                        else:
                            print("  Автомобиль не найден.")
                    input("Нажмите Enter...")
                elif sub == '3':
                    print("\n--- Список всех автомобилей ---")
                    cars_db.print_all()
                    input("Нажмите Enter...")
                elif sub == '4':
                    print("\n--- Поиск автомобиля по госномеру ---")
                    plate = input("Введите госномер: ").upper()
                    car = cars_db.get(plate)
                    if car:
                        print(car.display())
                        rentals = rentals_db.search_by_car(plate)
                        if rentals:
                            print("  История аренды:")
                            for r in rentals:
                                print(f"    {r.license_num} | Выдан: {r.issue_date} | Возврат: {r.return_date or 'не возвращён'}")
                        else:
                            print("  Нет записей об аренде.")
                    else:
                        print("  Автомобиль не найден.")
                    input("Нажмите Enter...")
                elif sub == '5':
                    print("\n--- Поиск автомобиля по марке ---")
                    brand = input("Введите марку (или её часть): ").lower()
                    all_cars = cars_db.get_all_cars()
                    found = [c for c in all_cars if brand in c.brand.lower()]
                    if found:
                        print(f"Найдено автомобилей: {len(found)}")
                        for car in found:
                            print(f"  {car.plate} | {car.brand} | {car.color} | {car.year} | {'Доступен' if car.available else 'Занят'}")
                    else:
                        print("  Ничего не найдено.")
                    input("Нажмите Enter...")
                elif sub == '6':
                    print("\n--- Изменение статуса автомобиля ---")
                    plate = input("Введите госномер: ").upper()
                    car = cars_db.get(plate)
                    if not car:
                        print("  Автомобиль не найден.")
                    else:
                        print(f"Текущий статус: {'Доступен' if car.available else 'В ремонте/Занят'}")
                        if car.available:
                            cmd = input("Отправить в ремонт? (да/нет): ").lower()
                            if cmd in ('да', 'д', 'yes', 'y'):
                                active = rentals_db.search_by_car(plate)
                                active = [r for r in active if r.return_date is None]
                                if active:
                                    print("  Нельзя отправить в ремонт: автомобиль сейчас в аренде!")
                                else:
                                    car.available = False
                                    print("  Статус изменён: автомобиль в ремонте.")
                        else:
                            cmd = input("Вернуть из ремонта? (да/нет): ").lower()
                            if cmd in ('да', 'д', 'yes', 'y'):
                                car.available = True
                                print("  Статус изменён: автомобиль доступен.")
                    input("Нажмите Enter...")

        elif choice == '3':
            while True:
                clear_screen()
                print("--- РАБОТА С АРЕНДОЙ ---")
                print("1. Регистрация выдачи автомобиля")
                print("2. Регистрация возврата автомобиля")
                print("3. Просмотр всего журнала аренды")
                print("4. Применить сортировку распределением (упорядочить список)")
                print("0. Назад в главное меню")
                sub = input("Ваш выбор: ")

                if sub == '0':
                    break
                elif sub == '1':
                    print("\n--- Регистрация выдачи автомобиля ---")
                    lic = input("Номер ВУ клиента: ")
                    client = clients_db.search(lic)
                    if not client:
                        print("  Клиент не найден!")
                        input("Нажмите Enter...")
                        continue
                    plate = input("Госномер автомобиля: ").upper()
                    car = cars_db.get(plate)
                    if not car:
                        print("  Автомобиль не найден!")
                        input("Нажмите Enter...")
                        continue
                    if not car.available:
                        print("  Автомобиль недоступен (в ремонте или уже арендован).")
                        input("Нажмите Enter...")
                        continue
                    active_rentals = rentals_db.search_by_car(plate)
                    active_rentals = [r for r in active_rentals if r.return_date is None]
                    if active_rentals:
                        print("  Автомобиль уже находится в аренде!")
                        input("Нажмите Enter...")
                        continue
                    date = input_date("Дата выдачи (ГГГГ-ММ-ДД): ")
                    rentals_db.insert_sorted(Rental(lic, plate, date, None))
                    car.available = False
                    print("  Аренда зарегистрирована.")
                    input("Нажмите Enter...")
                elif sub == '2':
                    print("\n--- Регистрация возврата автомобиля ---")
                    lic = input("Номер ВУ клиента: ")
                    plate = input("Госномер автомобиля: ").upper()
                    rentals = rentals_db.search_by_client(lic)
                    active = None
                    for r in rentals:
                        if r.car_plate == plate and r.return_date is None:
                            active = r
                            break
                    if not active:
                        print("  Активная аренда не найдена.")
                    else:
                        ret_date = input_date("Дата возврата (ГГГГ-ММ-ДД): ")
                        active.return_date = ret_date
                        car = cars_db.get(plate)
                        if car:
                            car.available = True
                        print("  Возврат зарегистрирован.")
                    input("Нажмите Enter...")
                elif sub == '3':
                    print("\n--- Журнал аренды ---")
                    rentals_db.print_all()
                    input("Нажмите Enter...")
                elif sub == '4':
                    print("\n--- Сортировка распределением ---")
                    rentals_db.sort_by_distribution()
                    print("  Список аренды отсортирован по госномеру.")
                    input("Нажмите Enter...")

        elif choice == '0':
            print("Выход из программы.")
            break

if __name__ == "__main__":
    main()