def proc_file(file_name):
    with open(file_name, 'r') as file:
        lis = []
        for line in file:
            split_list = line.strip()
            row = [item.strip() for item in split_list.split(',')]
            lis.append(row)
    return lis[1:]


def shopping_cost_breakdown(shopping_list, product_map, product_country_map, tariff_map, country_map, home_country):
    results = []

    for product_code in shopping_list:
        product_name = ""
        product_industry = ""
        
        for product in product_map:
            if product[0].strip() == product_code.strip():
                product_name = product[2].strip()
                product_industry = product[1].strip()
                break

        available_options = []
        for row in product_country_map:
            if row[0].strip() == product_code.strip():
                country_code = row[1].strip()
                price = float(row[2].strip())
                available_options.append((country_code, price))

        best_country = ""
        best_total_cost = float('inf')
        best_tariff_pct = 0
        best_tariff_val = 0.0
        best_actual_cost = 0.0
        num_countries = len(available_options)
        
        for country_code, price in available_options:
            tariff_pct = 0
            
            for tariff_row in tariff_map:
                if tariff_row[0].strip() == country_code.strip() and tariff_row[1].strip() == product_industry.strip():
                    tariff_pct = int(tariff_row[2].strip())
                    break
            
            tariff_amount = price * (tariff_pct / 100.0)
            total_cost = price + tariff_amount
            
            if total_cost < best_total_cost:
                best_total_cost = total_cost
                best_country = country_code
                best_tariff_pct = tariff_pct
                best_tariff_val = tariff_amount
                best_actual_cost = price

        best_country_name = ""
        for country in country_map:
            if country[0].strip() == best_country.strip():
                best_country_name = country[1].strip()
                break

        results.append({
            'product_name': product_name,
            'num_countries': num_countries,
            'best_country': best_country_name,
            'actual_cost': best_actual_cost,
            'tariff_pct': best_tariff_pct,
            'tariff_val': best_tariff_val,
            'total_cost': best_total_cost
        })
    
    return results


def print_shopping_breakdown(results):
    print('---------------------------------------------------------------------------------------------------------------------')
    print('| Product Name            | Countries | Best Country      | Actual Cost | Tariff % | Tariff Val | Total Cost        |')
    print('---------------------------------------------------------------------------------------------------------------------')
    
    total_actual = 0.0
    total_tariff = 0.0
    total_grand = 0.0
    
    for item in results:
        total_actual = total_actual + item['actual_cost']
        total_tariff = total_tariff + item['tariff_val']
        total_grand = total_grand + item['total_cost']
        print(f"| {item['product_name']:<23} | {item['num_countries']:>9} | {item['best_country']:<17} | $ {item['actual_cost']:>9,.2f} | {item['tariff_pct']:>7.1f}% | $ {item['tariff_val']:>8,.2f} | $ {item['total_cost']:>11,.2f}     |")
    
    print('---------------------------------------------------------------------------------------------------------------------')
    print(f"Cost Before Tariff: $ {total_actual:,.2f}")
    print(f"Total Tariff Paid: $ {total_tariff:,.2f}")
    print(f"Grand Total: $ {total_grand:,.2f}")


def partD():
    country_map = proc_file('country.txt')
    tariff_map = proc_file('tariff.txt')
    product_map = proc_file('product.txt')
    product_country_map = proc_file('product_country.txt')
    shopping_list_data = proc_file('shopping_list.txt')
    product_codes = []

    for row in shopping_list_data:
        product_codes.append(row[0])

    results = shopping_cost_breakdown(product_codes, product_map, product_country_map, tariff_map, country_map, 'US')
    print_shopping_breakdown(results)

if __name__ == '__main__':
    partD()