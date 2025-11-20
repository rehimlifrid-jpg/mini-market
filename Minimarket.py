
import json, os, time

# --- Fayllar ---
if not os.path.exists("users.json"):
    users = {"ferid":{"password":"1234","balance":100}}
    json.dump(users, open("users.json","w",encoding="utf-8"), indent=2, ensure_ascii=False)
else:
    users = json.load(open("users.json","r",encoding="utf-8"))

if not os.path.exists("products.json"):
    products = {
        "Geyim":[{"name":"Köynək","price":12.5},{"name":"Hudi","price":45},{"name":"Cins","price":60}],
        "Elektronika":[{"name":"Qulaqlıq","price":25},{"name":"Powerbank","price":30},{"name":"Siçan","price":20}]
    }
    json.dump(products, open("products.json","w",encoding="utf-8"), indent=2, ensure_ascii=False)
else:
    products = json.load(open("products.json","r",encoding="utf-8"))

# --- Login ---
username = input("İstifadəçi adı: ")
if username not in users:
    print("Belə istifadəçi yoxdur."); exit()

wrong = 0
while True:
    password = input("Şifrə: ")
    if password == users[username]["password"]:
        print("Uğurlu giriş!"); break
    else:
        wrong +=1
        print("Yanlış şifrə.")
        if wrong==3:
            for i in range(10,0,-1):
                print(f"{i} saniyə qaldı...", end="\r"); time.sleep(1)
            wrong =0

# --- Yüklə basket & fav ---
basket_file = f"basket_{username}.json"
fav_file = f"favorites_{username}.json"
history_file = f"history_{username}.log"

basket = json.load(open(basket_file,"r",encoding="utf-8")) if os.path.exists(basket_file) else []
fav = json.load(open(fav_file,"r",encoding="utf-8")) if os.path.exists(fav_file) else []

# --- Main Loop ---
while True:
    print(f"\n--- Əsas menyu ---\n1) Kateqoriyalar\n2) Səbətim\n3) Favoritlərim\n4) Tarixçə\n5) Şifrə dəyiş\n6) Balansım\n0) Çıxış")
    ch = input("Seçim: ")

    if ch=="0": break

    elif ch=="1": # kateqoriyalar
        for idx, cat in enumerate(products,1): print(f"{idx}) {cat}")
        sel = input("Kateqoriya seç (0→geri): ")
        if sel=="0": continue
        try: cat_name=list(products.keys())[int(sel)-1]
        except: print("Yanlış seçim"); continue

        items = products[cat_name]
        for idx, p in enumerate(items,1): print(f"{idx}) {p['name']} — {p['price']} AZN")
        sel2 = input("Məhsul ID seç (0→geri): ")
        if sel2=="0": continue
        try: product = items[int(sel2)-1]
        except: print("Yanlış ID"); continue

        while True:
            qty_input = input("Miqdar: ")
            try: qty = int(qty_input)
            except: print("Yalnız tam ədəd"); continue
            if qty<=0: print("Miqdar düzgün deyil"); continue
            break

        act = input("B→Səbət | F→Favorit | X→Ləğv: ").upper()
        if act=="B":
            basket.append({"name":product["name"],"price":product["price"],"qty":qty,"total":qty*product["price"]})
            json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
            print("Səbətə əlavə edildi.")
        elif act=="F":
            fav.append(product)
            json.dump(fav, open(fav_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
            print("Favoritlərə əlavə edildi.")

    elif ch=="2": # Səbət
        if not basket: print("Səbət boşdur."); continue
        total=sum([i["total"] for i in basket])
        for idx,i in enumerate(basket,1): print(f"{idx}) {i['name']} x{i['qty']} — {i['total']} AZN")
        print(f"Cəm: {total} AZN")
        cmd = input("Əmrlər: qty id miqdar | remove id | clear | checkout | 0→geri\n>>> ")
        if cmd=="0": continue
        parts=cmd.split()
        if parts[0]=="qty":
            try: i=int(parts[1])-1; new=int(parts[2])
            except: print("Yanlış format"); continue
            basket[i]["qty"]=new; basket[i]["total"]=new*basket[i]["price"]
            json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
        elif parts[0]=="remove":
            try: i=int(parts[1])-1; basket.pop(i)
            except: print("Yanlış ID"); continue
            json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
        elif parts[0]=="clear":
            basket=[]; json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
        elif parts[0]=="checkout":
            total=sum([i["total"] for i in basket])
            if users[username]["balance"]>=total:
                users[username]["balance"]-=total
                json.dump(users, open("users.json","w",encoding="utf-8"), indent=2, ensure_ascii=False)
                basket=[]; json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
                print("Alış uğurlu!")
                open(history_file,"a",encoding="utf-8").write(time.strftime("%Y-%m-%d %H:%M:%S")+" - CHECKOUT_SUCCESS\n")
            else:
                print("Balans kifayət etmir!"); open(history_file,"a",encoding="utf-8").write(time.strftime("%Y-%m-%d %H:%M:%S")+" - CHECKOUT_FAIL\n")

    elif ch=="3": # Favorit
        if not fav: print("Favorit boşdur."); continue
        for idx,p in enumerate(fav,1): print(f"{idx}) {p['name']} — {p['price']} AZN")
        sel = input("Səbətə atmaq üçün ID (0→geri): ")
        if sel=="0": continue
        try: product = fav[int(sel)-1]
        except: print("Yanlış ID"); continue
        while True:
            qty_input = input("Miqdar: ")
            try: qty = int(qty_input)
            except: print("Yalnız tam ədəd"); continue
            if qty<=0: print("Miqdar düzgün deyil"); continue
            break
        basket.append({"name":product["name"],"price":product["price"],"qty":qty,"total":qty*product["price"]})
        json.dump(basket, open(basket_file,"w",encoding="utf-8"), indent=2, ensure_ascii=False)
        print("Səbətə əlavə edildi.")

    elif ch=="4": # Tarixçə
        if os.path.exists(history_file):
            lines=open(history_file,"r",encoding="utf-8").read().splitlines()
            for line in lines[-20:]: print(line)
        else: print("Tarixçə boşdur.")

    elif ch=="5": # Şifrə dəyiş
        old=input("Köhnə şifrə: ")
        if old!=users[username]["password"]: print("Yanlış şifrə."); continue
        new=input("Yeni şifrə: ")
        if len(new)<4: print("Minimum 4 simvol"); continue
        users[username]["password"]=new; json.dump(users, open("users.json","w",encoding="utf-8"), indent=2, ensure_ascii=False)
        print("Şifrə dəyişdirildi.")

    elif ch=="6": # Balans
        print("Balansınız:",users[username]["balance"],"AZN")
