# Создать файл words.txt, содержащий 100 любых русских или английских слов,
# получить в коде информацию из этого файла и найти только те слова, которые начинаются 
# с согласной буквы и записать их в новый файл new_words.txt. 
# Информацию из нового файла вывести в консоль






# Задача №3
# Реализовать класс "Книга" с атрибутами "Название", "Автор", "Количество страниц", "Дата публикации" 
# Добавить методы для получения и для изменения всех атрибутов 
# + два метода для записи информации о книге в файл и для чтения этой информации из файла
###############################
class Book:
    name = ""
    author = ""
    villages = 0
    date = ""
###############################
    def __init__(self, Name, Author, Villages, Date):
        self.name = Name
        self.author = Author
        self.villages = Villages
        self.date = Date

    def setATTr(self, NEWName, NEWAuthor, NEWVillages, NEWDate):
        self.name = NEWName
        self.author = NEWAuthor
        self.villages = NEWVillages
        self.date = NEWDate
###############################
    def getName(self):
            return self.name
    def getauthor(self):
            return self.author
    def getvillages(self):
            return self.villages
    def getdate(self):
            return self.date
###############################
    def printAllInfo(self):
        print(f"Книга : {self.name}, Автор: {self.author}, Кол-во страниц : {self.villages}, Дата публикации : {self.date}")
###############################
    def saveToFile(self, fileName):
        try:
            with open(fileName, 'w', encoding='utf-8') as file:
                file.write(f"Книга : {self.name}\n")
                file.write(f"Автор : {self.author}\n")
                file.write(f"Кол-во страниц : {self.villages}\n")
                file.write(f"Дата публикации : {self.date}\n")
        finally:
            print(f"Информация успешно сохранена в файл {fileName}!")

    @staticmethod
    def readFromFile(fileName):
        try:
            with open(fileName, 'r', encoding='utf-8') as file:
                fileData = file.read()
                return fileData
        except FileNotFoundError:
            return f"Файл {fileName} не найден!"

###############################
def task1():
    Objeckt1 = Book("История Древней Русси", "Мединский", 200, "2025")
    Objeckt1.printAllInfo()


###############################
def task2():
    Objeckt1 = Book("Гроза", "Ф.Н.Островкий", 16, "1860")
    Objeckt1.saveToFile("OSTROV_BOOK.txt")
    print()
    Objeckt2 = Book("История Древней Русси", "Мединский", 200, "2025")
    Objeckt2.saveToFile("OSTROV_BOOK.txt")
    print(Objeckt1.readFromFile("OSTROV_BOOK.txt"))

def two(filehName, listsort):
    try:
        with open(filehName, 'w', encoding='utf-8') as file2:
            file2.write("Александр Сергеевич Пушкин (26 мая (6 июня) 1799,\n")
            file2.write("Москва — 29 января (10 февраля) 1837, Санкт-Петербург) — русский поэт,\n")
            file2.write("драматург и прозаик, литературный критик, переводчик, публицист, историк.\n")
            file2.write("Один из самых авторитетных литературных деятелей первой трети XIX века.\n")
            file2.write("Факты Родился: 6 июня 1799 года, Москва, Российская империя\n")
            file2.write("Умер: 29 января 1837 года (37 лет), Санкт-Петербург, \n")
            file2.write("Российская империя В браке с: Наталья Николаевна Гончарова (1831-1837 гг.) \n")
            file2.write("Родители: Надежда Осиповна Пушкина, Сергей Львович Пушкин \n")
            file2.write("Дети: Наталья Александровна Пушкина, Григорий Александрович Пушкин,\n")
            file2.write("Александр Александрович Пушкин, Мария Александровна Гартунг \n") 
    finally:
        print(f"Информация успешно сохранена в файл {filehName}!")
        with open(filehName, "r" , encoding="utf-8") as file2:        
            print(file2.read())

###############################
def main():
    while True:
        choice = input("Выберите условие (1-3) -> ")
        if choice == "q":
            print('выход из программы')
            break
        else:        
            if (choice == "1"):
                print("1")
            elif (choice == "2"):
                filehName = str(input("ВВЕДИТЕ ИМЯ ФАЙЛА -> ")) + ".txt"
                listsort =["й","ц","к","н","г","ш","щ","з","х","ф","в","п","р","л","д","ж","ч","с","м","т","б"]
                two(filehName,listsort)
            elif (choice == "3"):
                task2  
            else:
                print('error')



if __name__ == "__main__":
    main()
###############################