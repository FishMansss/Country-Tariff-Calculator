def proc_file(file_name):
    with open(file_name, 'r') as file:
        lis = []
        for line in file:
            split_list = line.strip()
            lis.append(split_list.split(','))
    return lis[1:]

def outrageous_tariffs(tariff_map, country_map):
    countries = []
    for row in tariff_map:
        if int(row[2]) > 90:
            country_code = row[0]
            for country in country_map:
                if country[0] == country_code:
                    countries.append(country[1])
                    break
                
    # dont mind the nesting :)
    return sorted(set(countries))


def tariff_free(tariff_map, country_map):
    tariffed_countries = []

    for row in tariff_map:
        tariffed_countries.append(row[0])
    
    tariff_free_names = []
    
    for country in country_map:
        country_code = country[0]
        country_name = country[1]
        if country_code not in tariffed_countries:
            tariff_free_names.append(country_name)
    
    return sorted(tariff_free_names)


def selective_tariff(tariff_map, country_map):
    results = []
    country_count = {}
    country_industries = {}
    
    for row in tariff_map:
        country_code = row[0]
        industry = row[1]
        
        if country_code not in country_count:
            country_count[country_code] = 0
            country_industries[country_code] = []
        
        country_count[country_code] += 1
        country_industries[country_code].append(industry)
    
    all_industries = []
    for row in tariff_map:
        if row[1] not in all_industries:
            all_industries.append(row[1])

    for country_code in country_count:
        if country_count[country_code] < 5:
            country_name = ""
            for country in country_map:
                if country[0] == country_code:
                    country_name = country[1]
                    break

            for industry in all_industries:
                if industry not in country_industries[country_code]:
                    results.append((country_name, industry))
    
    results.sort()
    return results

def partC():
    country_map = proc_file('country.txt')
    tariff_map = proc_file('tariff.txt')

    outrageous = outrageous_tariffs(tariff_map, country_map)
    tariff = tariff_free(tariff_map, country_map)
    selective = selective_tariff(tariff_map, country_map)

    print('---------------------------------------')
    print('| Country                             |')
    print('---------------------------------------')

    for name in outrageous:
        print(f'| {name:<35} |')
    print('---------------------------------------')

    print()

    print('-----------------------------')
    print('| Country                   |')
    print('-----------------------------')

    for country in tariff:
        print(f'| {country:<25} |')
    print('-----------------------------')

    print()

    print('----------------------------------------------')
    print('| Country                    | Industry      |')
    print('----------------------------------------------')
    for country, industry in selective:
        print(f'| {country:<26} | {industry:<13} |')
    print('----------------------------------------------')


if __name__ == '__main__':
    partC()