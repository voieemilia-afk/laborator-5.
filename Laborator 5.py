# functii_studenti.py

def suma_cifrelor(n: int) -> str:
	n = abs(n)
	s = 0
	for c in str(n):
		s += int(c)
	return f"Suma cifrelor lui {n} este {s}."


def cmmdc(a: int, b: int) -> str:
	if a == 0 and b == 0:
		return "Eroare: CMMDC nu este definit pentru (0, 0)."
	a = abs(a)
	b = abs(b)
	while b:
		a, b = b, a % b
	return f"CMMDC = {a}."


def cmmmc(a: int, b: int) -> str:
	if a == 0 or b == 0:
		return "Eroare: CMMMC nu este definit dacă unul dintre numere este 0."
	x, y = abs(a), abs(b)
	while y:
		x, y = y, x % y
	return f"CMMMC({a}, {b}) = {abs(a * b) // x}."


def numar_divizori(n: int) -> str:
	if n <= 0:
		return "Eroare: n trebuie să fie pozitiv."
	cnt = 0
	for i in range(1, n + 1):
		if n % i == 0:
			cnt += 1
	return f"Numărul de divizori ai lui {n} este {cnt}."


def lista_prime_pana_la(n: int) -> str:
	if n < 2:
		return "Nu există numere prime."
	prime = []
	for x in range(2, n + 1):
		ok = True
		for d in range(2, x):
			if x % d == 0:
				ok = False
		if ok:
			prime.append(x)
	return "Numere prime până la " + str(n) + ": " + ", ".join(str(p) for p in prime)


def filtreaza_pare(lista: list[int]) -> str:
	pare = [x for x in lista if x % 2 == 0]
	if not pare:
		return "Nu există numere pare."
	return "Numere pare: " + ", ".join(str(x) for x in pare)


def produs_scalar(v1: list[float], v2: list[float]) -> str:
	if len(v1) != len(v2):
		return "Eroare: lungimi diferite."
	s = 0
	for i in range(len(v1)):
		s += v1[i] * v2[i]
	return f"Produsul scalar este {s}."


def medie_ponderata(valori: list[float], ponderi: list[float]) -> str:
	if not valori or len(valori) != len(ponderi):
		return "Eroare: liste invalide."
	suma = 0
	suma_p = 0
	for i in range(len(valori)):
		suma += valori[i] * ponderi[i]
		suma_p += ponderi[i]
	if suma_p <= 0:
		return "Eroare: suma ponderilor trebuie să fie > 0."
	return f"Media ponderată este {suma / suma_p}."


def rotire_dreapta(lista: list[int], k: int) -> str:
	if not lista:
		return "Lista este goală."
	k %= len(lista)
	return "Lista rotită: " + ", ".join(str(x) for x in lista[-k:] + lista[:-k])


def interclaseaza(l1: list[int], l2: list[int]) -> str:
	i = j = 0
	rez = []
	while i < len(l1) and j < len(l2):
		if l1[i] <= l2[j]:
			rez.append(l1[i])
			i += 1
		else:
			rez.append(l2[j])
			j += 1
	rez += l1[i:] + l2[j:]
	return "Interclasare: " + ", ".join(str(x) for x in rez)


def elimina_duplicate(lista: list[int]) -> str:
	rez = []
	for x in lista:
		if x not in rez:
			rez.append(x)
	return "Fără duplicate: " + ", ".join(str(x) for x in rez)


def frecventa_litere(text: str) -> str:
	f = {}
	for c in text:
		if c != " ":
			f[c] = f.get(c, 0) + 1
	if not f:
		return "Nu există caractere."
	return ", ".join(f"'{k}': {v}" for k, v in f.items())


def cel_mai_frecvent_cuvant(text: str) -> str:
	cuv = text.split()
	if not cuv:
		return "Nu există cuvinte."
	f = {}
	for c in cuv:
		f[c] = f.get(c, 0) + 1
	max_c = max(f, key=f.get)
	return f"Cel mai frecvent cuvânt este '{max_c}' (apariții: {f[max_c]})."


def este_isograma(text: str) -> str:
	t = text.replace(" ", "").lower()
	return f"'{text}' este isogramă." if len(t) == len(set(t)) else f"'{text}' NU este isogramă."


def numere_distincte(lista: list[int]) -> str:
	if not lista:
		return "Lista este goală."
	return "Toate numerele din listă sunt distincte." if len(lista) == len(set(lista)) else "Lista conține elemente care se repetă."


def timp_in_format(secunde: int) -> str:
	if secunde < 0:
		return "Eroare: numărul de secunde trebuie să fie nenegativ."
	h = secunde // 3600
	m = (secunde % 3600) // 60
	s = secunde % 60
	return f"{secunde} secunde înseamnă {h:02d}:{m:02d}:{s:02d}."


def parola_valida(parola: str) -> str:
	if len(parola) < 8:
		return "Parola invalidă: prea scurtă."
	if not any(c.isalpha() for c in parola):
		return "Parola invalidă: fără litere."
	if not any(c.isdigit() for c in parola):
		return "Parola invalidă: fără cifre."
	return "Parola este validă."


def in_binar(n: int) -> str:
	if n < 0:
		return "Eroare: număr negativ."
	return f"Reprezentarea în baza 2 a lui {n} este {bin(n)[2:]}."


def numar_unic(lista: list[int]) -> str:
	for x in lista:
		if lista.count(x) == 1:
			return f"Numărul unic este {x}."
	return "Eroare: nu există un singur element unic."


def sunt_anagrame(a: str, b: str) -> str:
	a = a.replace(" ", "").lower()
	b = b.replace(" ", "").lower()
	return f"'{a}' și '{b}' sunt anagrame." if sorted(a) == sorted(b) else f"'{a}' și '{b}' nu sunt anagrame."
