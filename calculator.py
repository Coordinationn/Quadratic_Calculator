# Imports
import math
from fractions import Fraction

# Title
print(r"""
  ___               _          _   _    
 / _ \ _  _ __ _ __| |_ _ __ _| |_(_)__ 
| (_) | || / _` / _` | '_/ _` |  _| / _|
 \__\_\\_,_\__,_\__,_|_| \__,_|\__|_\__|
  ___      _         _      _           
 / __|__ _| |__ _  _| |__ _| |_ ___ _ _ 
| (__/ _` | / _| || | / _` |  _/ _ \ '_|
 \___\__,_|_\__|\_,_|_\__,_|\__\___/_|  
""")

# Basic info
expression = "b² - 4ac"
overlined_radical_top = "".join(f"{char}\u0305" for char in expression)

print("ax² + bx + c = 0 where a ≠ 0")
print("")
print(f"             -b ± \u221a{overlined_radical_top}")
print("Formula: x = ─────────────────")
print("                    2a")

# Cleans up inputs (if they're weird)
def parse_ts_twin(inputt):
    fr_input = inputt.strip().lower()
    if fr_input == "pi":
        return math.pi
    elif fr_input == "e":
        return math.e
    elif "/" in fr_input:
        return Fraction(fr_input)
    else:
        if "." in fr_input:
            return float(fr_input)
        else:
            return int(fr_input)

# Error detection for inputs
def ask_4_num(prompt_text, ban_zeros):
    while True:
        try:
            num = parse_ts_twin(input(prompt_text))

            if ban_zeros == True and num == 0:        # bans zeros if True
                print("Value can't be 0. Try again.")
                continue
                
            return num
        except ValueError:
            print("Enter a number!")

# Decimals into fractions
def make_frac(num, denom):
    return Fraction(num) / denom
        
# Coef check for 1
def is_it_1(num):
    if num == 1:
        return ""
    elif num == -1:
        return "-"
    else:
        return f"{str(num)}"
        
# Find vertex
def jus_gimme_my_vertex(a, b, c):
    h = round_or_not(make_frac(-b, (2*a)))
    k = round_or_not(make_frac(c, 1) - make_frac(b**2, 4*a))
    return f"({h}, {k})"

# Rounding decision
def round_or_not(numba):
    if isinstance(numba, Fraction):
        return numba
    rounded_numba = round(numba, 3)
    if rounded_numba % 1 == 0:
        return(round(rounded_numba))
    else:
        return(rounded_numba)

# Factor formatting (for factored form)
def single_factor_format(root):
    if root == 0:
        return "(x)"
    elif root > 0:
        return f"(x - {abs(root)})"
    else:
        return f"(x + {abs(root)})"

# Factored/intercept form
def factor_ts_vro(factor1, factor2, big_a):
    factored_form_list = []
    if big_a != 1:
        factored_form_list.append(str(round_or_not(big_a)))
    factored_form_list.append(single_factor_format(round_or_not(factor1)))
    factored_form_list.append(single_factor_format(round_or_not(factor2)))

    return "".join(factored_form_list)

# Vertex form
def vertex_form_ts_vro(a, b, c):
    h = round_or_not(make_frac(-b, (2*a)))
    k = round_or_not(make_frac(c, 1) - make_frac(b**2, 4*a))
    
    display_sign_4_k = "+" if k > 0 else "" if k == 0 else "-"

    if h == 0:
        inner_part = "(x)²"
    else:
        display_sign_4_h = "-" if h > 0 else "" if h == 0 else "+"
        inner_part = f"(x {display_sign_4_h} {abs(round_or_not(h))})²"
        
    vertex_form = f"{is_it_1(round_or_not(a))}{inner_part} {display_sign_4_k} {abs(round_or_not(k))}"
    return vertex_form

# Finding roots
def solve_this_quadratic(a,b,c):
    discriminant = b*b - 4*a*c
    if discriminant < 0:
        print()
        print("No real solutions")
        print(f"Vertex Form: {vertex_form_ts_vro(a, b, c)}")
        print(f"Vertex: {jus_gimme_my_vertex(a, b, c)}")
        exit()
    
    bottom = 2*a
    if bottom == 0:
        print("This isn't a quadratic!")
        exit()

    disc_as_int = round(discriminant)
    sqrt_int = math.isqrt(disc_as_int)
    
    if sqrt_int * sqrt_int == disc_as_int:
        ans_1 = make_frac(-b + sqrt_int, bottom)
        ans_2 = make_frac(-b - sqrt_int, bottom)
    else:
        discriminant_sqrt = math.sqrt(discriminant)
        ans_1 = round_or_not((-b + discriminant_sqrt) / bottom)
        ans_2 = round_or_not((-b - discriminant_sqrt) / bottom)
        
    answerz = f"x₁ = {ans_1}, x₂ = {ans_2}"
    
    # Write out different forms (factored & vertex)
    print()
    print(f"Factored/Intercept Form: {factor_ts_vro(ans_1, ans_2, round_or_not(a))}")
    print(f"Vertex Form: {vertex_form_ts_vro(a, b, c)}")
    print(f"Vertex: {jus_gimme_my_vertex(a, b, c)}")
    
    return f"Zeros: {answerz}"

    # User inputs numbers
while True:
    user_num_a = ask_4_num("Enter a: ", ban_zeros = True)

    user_num_b = ask_4_num("Enter b: ", ban_zeros = False)

    user_num_c = ask_4_num("Enter c: ", ban_zeros = False)

    # Equation display
    display_nums = []
    display_nums.append(f"{is_it_1(round_or_not(user_num_a))}x²")

    if user_num_b != 0:
        display_sign_b = "+" if user_num_b > 0 else "-"
        display_nums.append(display_sign_b)
        display_nums.append(f"{is_it_1(round_or_not(abs(user_num_b)))}x")

    if user_num_c != 0:
        display_sign_c = "+" if user_num_c > 0 else "-"
        display_nums.append(display_sign_c)
        display_nums.append(f"{round_or_not(abs(user_num_c))}")

    equation = " ".join(display_nums)
    user_conf = input(f"Is this your equation? {equation} = 0: ").strip().lower()

    # To solve or not to solve
    if user_conf == "yes":
        print(solve_this_quadratic(user_num_a, user_num_b, user_num_c))
        break
    else:
        print("Try again")

# Fuck you SymPy (jk lol)