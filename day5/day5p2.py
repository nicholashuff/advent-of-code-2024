def followsAllRules(rules, pages):
    for rule in rules:
        if not followsRule(rule, pages):
            return False
    return True

def followsRule(rule, pages):
    return pages.index(rule[0]) < pages.index(rule[1])

def fixPagesOrder(rules, pages):
    applicableRules = [rule for rule in rules if (rule[0] in pages and rule[1] in pages)]
    while (not followsAllRules(applicableRules, pages)):
        for rule in applicableRules:
            while (not followsRule(rule, pages)):
                indexFirst = pages.index(rule[0])
                indexSecond = pages.index(rule[1])
                if (indexFirst > 0):
                    pages.insert(indexFirst - 1, pages.pop(indexFirst))
                else:
                    pages.insert(indexSecond + 1, pages.pop(indexSecond))

def getTotalOfMiddlePrintedRows(rules, pagesList):
    fixed = []
    for pages in pagesList:
        valid = True
        for rule in rules:
            if rule[0] in pages and rule[1] in pages:
                if not followsRule(rule, pages):
                    valid = False
                    break
        if not valid:
            fixPagesOrder(rules, pages)
            fixed.append(pages)

    total = 0
    for pages in fixed:
        total += pages[len(pages) // 2]

    return total

def load():
    rules = []
    pagesList = []
    with open('day5/day5.txt', 'r') as file:
        for line in file:
            if ("|" in line):
                rules.append(list(map(lambda n: int(n), line.strip().split('|'))))
            elif("," in line):
                pagesList.append(list(map(lambda n: int(n), line.strip().split(','))))
    return rules, pagesList

rules, pagesList = load()
total = getTotalOfMiddlePrintedRows(rules, pagesList)
print(total)