import tkinter as tk
from tkinter import messagebox
import random

# --- 1. DATI ---
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
]

# --- 2. FUNKCIJAS ---
# Uzzīmē sarakstu uz tāfeles (gan pilno ar filtru, gan meklēšanas rezultātus).
def atjaunot_sarakstu(avots=None):
    saraksta_logs.delete(0, tk.END)
    dati = katalogs if avots is None else avots
    for nr, i in enumerate(dati, 1):
        if avots is None and filtra_var.get() and i["statuss"] != "Plānots":
            continue
        saraksta_logs.insert(tk.END, f"{nr}. {i['nosaukums']} ({i['tips']} | {i['zanrs']}) - {i['vertejums']}/10 [{i['statuss']}]")

# Pārbauda ievadītos laukus (tukšumi, skaitlis 0-10) un pievieno ierakstu.
def pievienot_ierakstu():
    nos, zanrs, vert_txt = ievades["Nosaukums"].get().strip(), ievades["Žanrs"].get().strip(), ievades["Vērtējums (0-10)"].get().strip()
    if not nos or not zanrs:
        return messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
    try:
        vert = int(vert_txt)
        if not (0 <= vert <= 10): raise ValueError
    except ValueError:
        return messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")

    katalogs.append({"nosaukums": nos, "tips": tips_var.get(), "zanrs": zanrs, "vertejums": vert, "statuss": statuss_var.get()})
    for lauks in ievades.values(): lauks.delete(0, tk.END)
    tips_var.set("Filma"); statuss_var.set("Plānots")
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nos}")

# Izvelk nejaušu plānoto ierakstu ar random.choice().
def ieteikt_sovakaram():
    planotie = [i for i in katalogs if i["statuss"] == "Plānots"]
    if not planotie:
        return messagebox.showinfo("Ieteikums", "Nav neviena plānota ieraksta!")
    izvele = random.choice(planotie)
    messagebox.showinfo("Ko šovakar?", f"Šovakar iesaku: {izvele['nosaukums']} ({izvele['tips']} | {izvele['zanrs']})!")

# Meklē pēc nosaukuma vai žanra daļas (ignorējot burtu lielumu).
def meklet_ierakstu():
    vaic = ievade_meklesana.get().strip().lower()
    if not vaic: return atjaunot_sarakstu()
    atrastie = [i for i in katalogs if vaic in i["nosaukums"].lower() or vaic in i["zanrs"].lower()]
    if not atrastie:
        return messagebox.showinfo("Meklēšana", "Nekas netika atrasts!")
    atjaunot_sarakstu(atrastie)

# Aprēķina kopējo skaitu, vidējo un labāko ar for ciklu (bez sum() un max()).
def paradit_statistiku():
    summa = skaits = 0
    maks, labakais = -1, "Nav"
    for i in katalogs:
        if i["vertejums"] > 0:
            summa += i["vertejums"]; skaits += 1
            if i["vertejums"] > maks:
                maks, labakais = i["vertejums"], f"{i['nosaukums']} ({i['vertejums']}/10)"
    vid = round(summa / skaits, 2) if skaits > 0 else 0
    messagebox.showinfo("Statistika", f"Kopā: {len(katalogs)}\nNovērtēti: {skaits}\nVidējais: {vid}/10\nLabākais: {labakais}")

# Izdzēš sarakstā iezīmēto ierakstu ar apstiprinājuma logu.
def dzest_izveleto():
    if not katalogs: return messagebox.showwarning("Uzmanību", "Katalogs ir tukšs!")
    iez = saraksta_logs.curselection()
    if not iez: return messagebox.showwarning("Uzmanību", "Vispirms izvēlies ierakstu sarakstā!")
    if filtra_var.get() or ievade_meklesana.get().strip():
        return messagebox.showinfo("Padoms", "Lai dzēstu, vispirms notīri meklēšanu un filtru.")
    if messagebox.askyesno("Apstiprinājums", f"Dzēst '{katalogs[iez[0]]['nosaukums']}'?"):
        katalogs.pop(iez[0])
        atjaunot_sarakstu()

# --- 3. DIZAINS UN LOGS (Dark Mode + 2 kolonnas) ---
FONS, PANELIS, LAUKS, AKCENTS, TEKSTS = "#1e1e2e", "#2a2a3c", "#3b3b52", "#7c3aed", "#f8fafc"
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs")
logs.geometry("800x450")
logs.configure(bg=FONS)
logs.resizable(False, False)

tk.Label(logs, text=" FILMU UN SPĒĻU KATALOGS ", font=("Segoe UI", 14, "bold"), bg=AKCENTS, fg=TEKSTS, pady=10).pack(fill=tk.X)
saturs = tk.Frame(logs, bg=FONS)
saturs.pack(fill=tk.BOTH, expand=True, padx=14, pady=12)

# Kreisā kolonna: ievades forma
formas_ramis = tk.LabelFrame(saturs, text=" Jauns ieraksts ", font=("Segoe UI", 10, "bold"), bg=PANELIS, fg="#c4b5fd", padx=12, pady=8)
formas_ramis.grid(row=0, column=0, sticky="ns", padx=(0, 12))

ievades = {}
for rinda_nr, nos in enumerate(["Nosaukums", "Žanrs", "Vērtējums (0-10)"]):
    tk.Label(formas_ramis, text=f"{nos}:", bg=PANELIS, fg=TEKSTS, font=("Segoe UI", 10)).grid(row=rinda_nr, column=0, sticky="w", pady=5)
    l = tk.Entry(formas_ramis, width=21, font=("Segoe UI", 10), bg=LAUKS, fg=TEKSTS, insertbackground=TEKSTS)
    l.grid(row=rinda_nr, column=1, padx=(8, 0), pady=5)
    ievades[nos] = l

tips_var, statuss_var = tk.StringVar(value="Filma"), tk.StringVar(value="Plānots")
for rinda_nr, (nos, var, opcijas) in enumerate([("Tips", tips_var, ("Filma", "Spēle")), ("Statuss", statuss_var, ("Plānots", "Pabeigts"))], 3):
    tk.Label(formas_ramis, text=f"{nos}:", bg=PANELIS, fg=TEKSTS, font=("Segoe UI", 10)).grid(row=rinda_nr, column=0, sticky="w", pady=5)
    om = tk.OptionMenu(formas_ramis, var, *opcijas)
    om.config(width=14, bg=LAUKS, fg=TEKSTS, highlightthickness=0)
    om.grid(row=rinda_nr, column=1, sticky="w", padx=(8, 0), pady=5)

tk.Button(formas_ramis, text="+ Pievienot katalogam", bg="#10b981", fg="#06281e", font=("Segoe UI", 10, "bold"), width=24, command=pievienot_ierakstu).grid(row=5, column=0, columnspan=2, pady=(14, 2))

# Labā kolonna: meklēšana, saraksts un darbības
saraksta_ramis = tk.LabelFrame(saturs, text=" Mans saraksts un rīki ", font=("Segoe UI", 10, "bold"), bg=PANELIS, fg="#c4b5fd", padx=12, pady=8)
saraksta_ramis.grid(row=0, column=1, sticky="nsew")

mekl_r = tk.Frame(saraksta_ramis, bg=PANELIS)
mekl_r.pack(fill=tk.X, pady=(0, 5))
tk.Label(mekl_r, text="Meklēt:", bg=PANELIS, fg=TEKSTS, font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT)
ievade_meklesana = tk.Entry(mekl_r, width=22, font=("Segoe UI", 10), bg=LAUKS, fg=TEKSTS, insertbackground=TEKSTS)
ievade_meklesana.pack(side=tk.LEFT, padx=6)
tk.Button(mekl_r, text="Meklēt", bg="#2563eb", fg=TEKSTS, font=("Segoe UI", 9, "bold"), command=meklet_ierakstu).pack(side=tk.LEFT, padx=2)
tk.Button(mekl_r, text="Visi", bg="#475569", fg=TEKSTS, font=("Segoe UI", 9), command=lambda: [ievade_meklesana.delete(0, tk.END), atjaunot_sarakstu()]).pack(side=tk.LEFT, padx=2)

filtra_var = tk.BooleanVar(value=False)
tk.Checkbutton(saraksta_ramis, text="Rādīt tikai 'Plānots'", variable=filtra_var, bg=PANELIS, fg=TEKSTS, selectcolor=LAUKS, activebackground=PANELIS, activeforeground=TEKSTS, command=atjaunot_sarakstu).pack(anchor="w")

saraksta_logs = tk.Listbox(saraksta_ramis, width=54, height=11, font=("Consolas", 10), bg="#181825", fg=TEKSTS, selectbackground=AKCENTS, borderwidth=0, highlightthickness=1, highlightbackground=LAUKS)
saraksta_logs.pack(fill=tk.BOTH, expand=True, pady=5)

pogu_r = tk.Frame(saraksta_ramis, bg=PANELIS)
pogu_r.pack(pady=(4, 0))
for kol, (teksts, krasa, komanda) in enumerate([("🎲 Ko šovakar?", AKCENTS, ieteikt_sovakaram), ("📊 Statistika", "#0891b2", paradit_statistiku), ("🗑 Dzēst", "#dc2626", dzest_izveleto)]):
    tk.Button(pogu_r, text=teksts, bg=krasa, fg=TEKSTS, font=("Segoe UI", 9, "bold"), width=15, command=komanda).grid(row=0, column=kol, padx=4)

# --- 4. PALAIŠANA ---
atjaunot_sarakstu()
logs.mainloop()