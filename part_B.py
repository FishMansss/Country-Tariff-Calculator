def proc_file(file_name):
    with open(file_name, 'r') as file:
        lis = []
        for line in file:
            split_list = line.strip()
            lis.append(split_list.split(','))
    return lis[1:]

def load_country_mapping(country_file):
    country_data = proc_file(country_file)
    country_map = {}
    for row in country_data:
        if len(row) >= 2:
            code = row[0].strip()
            name = row[1].strip()
            country_map[code] = name
    return country_map

def load_product_mapping(product_file):
    product_data = proc_file(product_file)
    product_map = {}
    for row in product_data:
        if len(row) >= 3:
            pid = row[0].strip()
            product_name = row[2].strip()
            product_map[pid] = product_name
    return product_map

def find_number_of_products(product_data):
    counts = {}
    for row in product_data:
        industry = row[1].strip()
        if industry in counts:
            counts[industry] += 1
        else:
            counts[industry] = 1
    number = [[name, count] for name, count in counts.items()]
    number.sort(key=lambda x: x[1], reverse=True)
    return number[:5]

def exclusive_products(product_country_data, country_map, product_map):
    product_counts = {}
    
    for row in product_country_data:
        pid = row[0].strip()
        country_code = row[1].strip()
        
        if pid not in product_counts:
            product_counts[pid] = []
        
        product_counts[pid].append(country_code)
    
    exclusive = []
    for pid, country_codes in product_counts.items():
        if len(country_codes) == 1:
            country_code = country_codes[0]
            country_name = country_map.get(country_code, country_code)
            product_name = product_map.get(pid, pid)
            exclusive.append([pid, product_name, country_name])    
    return exclusive

def countries_with_most_exclusives(product_country_data, country_map):
    exclusive_counts = {}
    product_counts = {}
    
    for row in product_country_data:
        pid = row[0].strip()
        country_code = row[1].strip()
        
        if pid not in product_counts:
            product_counts[pid] = []
        
        product_counts[pid].append(country_code)
    
    for pid, country_codes in product_counts.items():
        if len(country_codes) == 1:
            country_code = country_codes[0]
            country_name = country_map.get(country_code, country_code)
            
            if country_name not in exclusive_counts:
                exclusive_counts[country_name] = 0
            exclusive_counts[country_name] += 1
    
    result = [[country, count] for country, count in exclusive_counts.items()]
    result.sort(key=lambda x: (-x[1], x[0]))
    
    return result

def most_productive_countries(product_country_data, country_map):
    country_counts = {}
    
    for row in product_country_data:
        country_code = row[1].strip()
        country_name = country_map.get(country_code, country_code)
        
        if country_name not in country_counts:
            country_counts[country_name] = 0
        country_counts[country_name] += 1
    
    result = [[country, count] for country, count in country_counts.items()]
    result.sort(key=lambda x: (-x[1], x[0]))
    
    return result
#

def most_widespread_products(product_country_data, product_map):
    product_country_counts = {}
    product_counts = []
    unique_counts = []
    result = []

    for row in product_country_data:
        pid = row[0].strip()
        country_code = row[1].strip()
        
        if pid not in product_country_counts:
            product_country_counts[pid] = set()
        product_country_counts[pid].add(country_code)


    for pid, countries in product_country_counts.items():
        product_name = product_map.get(pid, pid)
        count = len(countries)
        product_counts.append([product_name, count])
    product_counts.sort(key=lambda x: (-x[1], x[0]))
    
    if product_counts:
        seen_counts = set()
        for product_name, count in product_counts:
            if count not in seen_counts:
                unique_counts.append(count)
                seen_counts.add(count)
            if len(unique_counts) == 3:
                break

        for product_name, count in product_counts:
            if count in unique_counts:
                result.append([product_name, count])
        return result


def industries_with_fewest_exclusives(product_country_data, product_data):
    exclusive_pids = set()
    product_counts = {}
    
    for row in product_country_data:
        pid = row[0].strip()
        country_code = row[1].strip()
        
        if pid not in product_counts:
            product_counts[pid] = []
        
        product_counts[pid].append(country_code)
    
    for pid, country_codes in product_counts.items():
        if len(country_codes) == 1:
            exclusive_pids.add(pid)
    
    industry_counts = {}
    for row in product_data:
        pid = row[0].strip()
        industry = row[1].strip()
        
        if pid in exclusive_pids:
            if industry not in industry_counts:
                industry_counts[industry] = 0
            industry_counts[industry] += 1
    
    result = [[industry, count] for industry, count in industry_counts.items()]
    result.sort(key=lambda x: (x[1], x[0]))
    
    return result

def partB():
    country_map = load_country_mapping('country.txt')
    product_map = load_product_mapping('product.txt')
    
    product_data = proc_file('product.txt')
    number = find_number_of_products(product_data)
    print('------------------------------------------')
    print('| Industry          | Number of Products |')
    print('------------------------------------------')
    for industry, count in number:
        print(f'| {industry:<17} | {count:>18} |')
    print('------------------------------------------')
    
    print()
    
    product_country_data = proc_file('product_country.txt')  
    exclusive = exclusive_products(product_country_data, country_map, product_map)
    print('----------------------------------------------------------------------------------------------')
    print('| PID       | Product Name                             | Producing Country                   |')
    print('----------------------------------------------------------------------------------------------')
    for pid, product, country in exclusive:
        print(f'| {pid:<9} | {product:<40} | {country:<35} |')
    print('----------------------------------------------------------------------------------------------')
    
    print()
    
    countries_exclusives = countries_with_most_exclusives(product_country_data, country_map)
    print('--------------------------------------------------')
    print('| Country            | No. of Exclusive Products |')
    print('--------------------------------------------------')
    if countries_exclusives:
        max_count = countries_exclusives[0][1]
        for country, count in countries_exclusives:
            if count == max_count:
                print(f'| {country:<18} | {count:>25} |')
            else:
                break
    print('--------------------------------------------------')

    print()

    industries_exclusives = industries_with_fewest_exclusives(product_country_data, product_data)
    print('--------------------------------------------------')
    print('| Industry           | No. of Exclusive Products |')
    print('--------------------------------------------------')
    if industries_exclusives:
        min_count = industries_exclusives[0][1]
        for industry, count in industries_exclusives:
            if count == min_count:
                print(f'| {industry:<18} | {count:>25} |')
            else:
                break
    print('--------------------------------------------------')

    print()

    productive_countries = most_productive_countries(product_country_data, country_map)
    print('-------------------------------------------')
    print('| Country            | Number of Products |')
    print('-------------------------------------------')
    if productive_countries:
        max_count = productive_countries[0][1]
        for country, count in productive_countries:
            if count == max_count:
                print(f'| {country:<18} | {count:>18} |')
            else:
                break
    print('-------------------------------------------')


    print()
    
    widespread_products = most_widespread_products(product_country_data, product_map)
    print('------------------------------------------------------------------')
    print('| Product Name                             | Number of Countries |')
    print('------------------------------------------------------------------')
    for product, count in widespread_products:
        print(f'| {product:<40} | {count:>19} |')
    print('------------------------------------------------------------------')


if __name__ == "__main__":
    partB()
