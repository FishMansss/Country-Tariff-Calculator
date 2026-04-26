def proc_file(file_name):
    with open(file_name, 'r') as file:
        lis = []
        for line in file:
            split_list = line.strip()
            lis.append(split_list.split(','))
    return lis[1:]

def find_top_deficits(countries):
    deficits = []
    for country in countries:
        defi = round(float(country[2]) - float(country[3]),2)
        
        if len(deficits) < 5:
            deficits.append([defi, country[1]])
            deficits.sort(reverse=True)
        elif defi > min(deficits)[0]:
            deficits.append([defi, country[1]])
            deficits.sort(reverse=True)
            deficits.pop()
    return deficits

def partA():
    countries = proc_file('country.txt')
    deficits = find_top_deficits(countries)
    print('----------------------------------------------------')
    print('| Country           | Trade Deficit (BILLIONS USD) |')
    print('----------------------------------------------------')

    for country in deficits:
        print(f'| {country[1]:<17} | $ {country[0]:>26} |')
    print('----------------------------------------------------')



##idk if you want a test file only or if each part should output themselves or idk

if __name__ == "__main__":
    partA()