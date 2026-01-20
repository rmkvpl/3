# TODO Напишите функцию find_common_participants

def find_common_participants(group1, group2, separator=','):
    list1 = group1.split(separator)
    list2 = group2.split(separator)
    common = []
    for person in list1:
        if person in list2:
            common.append(person)

    common.sort()
    return common
participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

common_people = find_common_participants(participants_first_group,participants_second_group, '|')
print(common_people)

# TODO Провеьте работу функции с разделителем отличным от запятой
