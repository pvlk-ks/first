class diary:
 
    def __init__(self, file='diary.txt'):
        self.file = file
        self.subjects = self._load_data()
        self.text = ''
        
    def _load_data(self):
        subjects = {}
        try:
            with open(self.file, 'r', encoding='utf-8') as file:
                for line in file:
                    key, value = line.strip().split(':')
                    if value.strip():
                        subjects[key] = [int(i) for i in value.split(',')]
                    else:
                        subjects[key] = []
        except FileNotFoundError:
            with open(self.file, 'w', encoding='utf-8') as file: pass
        return subjects
                
    def check(self):
        for sub, grade in self.subjects.items():
            self.text += f'{sub}: {', '.join(str(i) for i in grade)}\n'
        return self.text if self.subjects != {} else 'Пусто'
    
    def adds(self, subject):
        self.text = f'Предмет "{subject}" добавлен.' if subject not in self.subjects else f'Предмет "{subject}" уже существует'
        self.subjects[subject] = []
        return self.text
    
    def dels(self, subject):
        if subject in self.subjects:
            self.text = f'\nПредмет "{subject}" удален.\n'
            del self.subjects[subject]
        else:
            self.text = f'\nПредмет "{subject}" не существует\n'
        return self.text
    
    def delg(self, subject, grade):
        if subject in self.subjects:
            self.text = f'\nОценка "{grade}" удалена из предмета "{subject}".\n'
            self.subjects[subject].remove(grade)
        else:
            self.text = f'\nПредмет "{subject}" или оценка "{grade}" не существует.\n'
        return self.text
        
                
    def addg(self, subject, grade):
        if subject in self.subjects:
            self.text = f'Оценка {grade} добавлена в предмет "{subject}".'
            self.subjects.get(subject).append(grade)
        else:
            self.text = f'Предмет "{subject}" не существует'
        return self.text
    
    def middle(self):
        for sub, grade in self.subjects.items():
            if grade != []:
                self.text += f'{sub}: {round(sum(grade) / len(grade), 1)}\n'
            else:
                self.text += f'{sub}: 0.0\n'
        return self.text
        
clas = diary()
run = True
while run:
    list = ['1. Посмотреть все предметы и оценки', '2. Добавить предмет', '3. Добавить оценку', '4. Удалить предмет и все его оценки', '5. Удалить оценку', '6. Средний балл', '7. Сохранить и выйти']
    
    try:
        
        a = int(input(f'{'\n'.join(list)}\nВыбирите задачу: '))
        
        match a:
                case 1:
                    print(clas.check())
                case 2:
                    sub = input('Введите новый предмет: ')
                    print(clas.adds(sub))
                case 3:
                    sub = input('Введите предмет: ')
                    gr = int(input('Введите новую оценку: '))
                    print(clas.addg(sub, gr))
                case 4:
                    sub = input('Введите предмет: ')
                    print(clas.dels(sub))
                case 5:
                    sub = input('Введите предмет: ')
                    gr = int(input('Введите оценку, которую нужно удалить: '))
                    print(clas.delg(sub, str(gr)))
                case 6:
                    print(clas.middle())
                case 7:
                    with open('diary.txt', 'w', encoding='utf-8') as file:
                        file.write(clas.check())
                    run = False
                    
    except (ValueError, NameError):
        print('Вы ввели не число.')