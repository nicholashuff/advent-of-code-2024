def followsRule(rule, pages):
    return pages.index(rule[0]) < pages.index(rule[1])

def getTotalOfMiddlePrintedRows(rules, pagesList):
    total = 0
    for pages in pagesList:
        valid = True
        for rule in rules:
            if rule[0] in pages and rule[1] in pages:
                if not followsRule(rule, pages):
                    valid = False
                    break
        if valid:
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