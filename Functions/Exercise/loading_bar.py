def loading_bar(current_number: int) -> str:


    if current_number != 100:
        percent_symbol_count = current_number // 10
        dot_symbol_count = 10 - percent_symbol_count

        loading_symbols = "%" * percent_symbol_count + "." * dot_symbol_count

        return f"{current_number}% [{loading_symbols}]\nStill loading..."


    return "100% Complete!\n[%%%%%%%%%%]"



number = int(input())
print(loading_bar(number))