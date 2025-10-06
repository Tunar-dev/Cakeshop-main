import os
import time
import sys
import random

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

class Cake:
    def __init__(self, name, ingredients, price):
        self.name = name
        self.ingredients = ingredients
        self.price = price

    def __str__(self):
        return f"{self.name} ({', '.join(self.ingredients)}) - {self.price}$"

class Seller:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

    def greet(self):
        slow_print(f"{self.name}: Salam! Şirniyyat mağazasına xoş gəlmisiniz.", 0.06)
        time.sleep(2)

    def ask_feeling(self):
        slow_print(f"{self.name}: Necəsiniz?", 0.06)
        time.sleep(2)

    def respond_feeling(self):
        slow_print(f"{self.name}: Əla! Sizə necə kömək edə bilərəm?", 0.06)
        time.sleep(2)

    def show_menu(self):
        slow_print(f"{self.name}: Buyurun menyumuz:", 0.06)
        for cake in self.cakes:
            slow_print(f"  >> {cake}", 0.04)
        time.sleep(2)

    def suggest_special(self):
        special = self.cakes[0]
        slow_print(f"{self.name}: Xüsusi tövsiyəmiz: {special.name}. Müştərilərimiz onu çox sevir!", 0.06)
        time.sleep(2)

    def explain_cake(self, cake):
        slow_print(f"{self.name}: {cake.name} içində bunlar var: {', '.join(cake.ingredients)}.", 0.06)
        time.sleep(2)

    def ask_payment(self):
        slow_print(f"{self.name}: Nə ilə ödəmək istəyirsiniz: nağd yoxsa kart?", 0.06)
        time.sleep(2)

    def process_payment(self, cake, buyer, method):
        slow_print(f"{self.name}: {method} ilə ödəniş edilir", 0.06)
        for _ in range(3):
            time.sleep(1)
            slow_print(".", 0.3)
        buyer.money -= cake.price
        slow_print(f"{self.name}: Ödəniş uğurla tamamlandı! Qalan balansınız: {buyer.money}$.", 0.06)

class Buyer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

    def greet(self):
        slow_print(f"{self.name}: Salam!", 0.06)
        time.sleep(2)

    def reply_feeling(self):
        slow_print(f"{self.name}: Yaxşıyam, təşəkkür edirəm!", 0.06)
        time.sleep(2)

    def ask_menu(self):
        slow_print(f"{self.name}: Hansı tortlarınız var?", 0.06)
        time.sleep(2)

    def ask_details(self, cake):
        slow_print(f"{self.name}: {cake.name} tortunun içində nə var?", 0.06)
        time.sleep(2)

    def choose_cake(self, cakes):
        selected = random.choice(cakes)
        slow_print(f"{self.name}: Mən {selected.name} tortunu seçirəm.", 0.06)
        time.sleep(2)
        return selected

    def choose_payment(self):
        method = random.choice(["nağd", "kart"])
        slow_print(f"{self.name}: {method} ilə ödəyəcəyəm.", 0.06)
        time.sleep(2)
        return method

def main():
    clear_terminal()

    cake1 = Cake("Kremli Tort", ["krem", "biskvit", "vanil"], 14)
    cake2 = Cake("Qozlu Tort", ["qoz", "şokolad", "şəkər"], 16)
    cake3 = Cake("Limonlu Tort", ["limon", "krem", "un"], 13)
    cake4 = Cake("Karamelli Tort", ["karamel", "süd", "yumurta"], 17)

    seller = Seller("Tunar", [cake1, cake2, cake3, cake4])
    buyer = Buyer("Elcan", 25)

    slow_print("=== Şirniyyat Mağazasına Xoş Gəlmisiniz! ===", 0.07)
    time.sleep(1)

    buyer.greet()
    seller.greet()

    seller.ask_feeling()
    buyer.reply_feeling()
    seller.respond_feeling()

    buyer.ask_menu()
    seller.show_menu()
    seller.suggest_special()

    chosen = buyer.choose_cake(seller.cakes)
    buyer.ask_details(chosen)
    seller.explain_cake(chosen)

    seller.ask_payment()
    method = buyer.choose_payment()
    seller.process_payment(chosen, buyer, method)

    slow_print("\n=== Alış-verişiniz üçün təşəkkür edirik! ===", 0.07)

if __name__ == "__main__":
    main()