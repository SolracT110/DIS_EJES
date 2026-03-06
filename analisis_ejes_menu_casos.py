
import math

# =============================
# FUNCIONES
# =============================

def esfuerzo_flexion(Kf, M, d):
    return (32 * Kf * M) / (math.pi * d**3)

def esfuerzo_torsion(Kfs, T, d):
    return (16 * Kfs * T) / (math.pi * d**3)

def von_mises_equivalente(sigma, tau):
    return math.sqrt(sigma**2 + 3 * tau**2)

def von_mises_max(sigma_m, sigma_a, tau_m, tau_a):
    return math.sqrt((sigma_m + sigma_a)**2 + 3*(tau_m + tau_a)**2)

def goodman(sigma_a_p, sigma_m_p, Se, Sut):
    return 1 / ((sigma_a_p/Se) + (sigma_m_p/Sut))

def soderberg(sigma_a_p, sigma_m_p, Se, Sy):
    return 1 / ((sigma_a_p/Se) + (sigma_m_p/Sy))

def gerber(sigma_a_p, sigma_m_p, Se, Sut):
    return 1 / ((sigma_a_p/Se) + (sigma_m_p/Sut)**2)

def asme_eliptico(sigma_a_p, sigma_m_p, Se, Sy):
    return 1 / math.sqrt((sigma_a_p/Se)**2 + (sigma_m_p/Sy)**2)


# =============================
# SELECCIÓN DE CASO
# =============================

print("====================================")
print(" ANALISIS DE FATIGA EN EJES")
print("====================================")
print("Seleccione el caso:")
print("1 - Ejercicio 7-1 (Libro)")
print("2 - Caso 2 del proyecto")
print("3 - Caso 3 del proyecto")

caso = int(input("Ingrese el numero del caso: "))


# =============================
# CASO 1 (Ejercicio 7-1)
# =============================

if caso == 1:

    d = 1.1
    D = 1.65
    r = 0.11

    Ma = 1260
    Mm = 0

    Ta = 0
    Tm = 1100

    Sut = 105000
    Sy = 82000
    Se = 29300

    q = 0.85
    qs = 0.88

    Kt = 1.68
    Kts = 1.42


# =============================
# CASO 2
# =============================

elif caso == 2:

    d = 1.10
    D = 1.65
    r = 0.11

    Ma = 1260
    Mm = 0

    Ta = 0
    Tm = 1100

    Sut = 105000
    Sy = 82000
    Se = 30000

    q = 0.85
    qs = 0.88

    Kt = 1.68
    Kts = 1.42


# =============================
# CASO 3
# =============================

elif caso == 3:

    d = 0.10
    D = 0.16
    r = 0.005

    Ma = 70
    Mm = 55

    Ta = 45
    Tm = 35

    Sut = 700
    Sy = 560
    Se = 210

    # dados en el problema
    Kf = 2.2
    Kfs = 1.8

    # valores equivalentes para mostrar resultados
    q = 1
    qs = 1
    Kt = Kf
    Kts = Kfs

else:
    print("Caso no valido")
    exit()


# =============================
# CÁLCULOS
# =============================

if caso != 3:
    Kf = 1 + q*(Kt - 1)
    Kfs = 1 + qs*(Kts - 1)

sigma_a = esfuerzo_flexion(Kf, Ma, d)
sigma_m = esfuerzo_flexion(Kf, Mm, d)

tau_a = esfuerzo_torsion(Kfs, Ta, d)
tau_m = esfuerzo_torsion(Kfs, Tm, d)

sigma_a_p = von_mises_equivalente(sigma_a, tau_a)
sigma_m_p = von_mises_equivalente(sigma_m, tau_m)

sigma_max_p = von_mises_max(sigma_m, sigma_a, tau_m, tau_a)

n_vm = Sy / sigma_max_p

n_goodman = goodman(sigma_a_p, sigma_m_p, Se, Sut)
n_soderberg = soderberg(sigma_a_p, sigma_m_p, Se, Sy)
n_gerber = gerber(sigma_a_p, sigma_m_p, Se, Sut)
n_asme = asme_eliptico(sigma_a_p, sigma_m_p, Se, Sy)


# =============================
# RESULTADOS
# =============================

print("\n====================================")
print("RESULTADOS")
print("====================================")

print("\n(a) Sensibilidades a la muesca")
print("q =", q)
print("q_cortante =", qs)

print("\n(b) Factores de concentracion")
print("Kt =", Kt)
print("Kts =", Kts)

print("\n(c) Factores de concentracion por fatiga")
print("Kf =", Kf)
print("Kfs =", Kfs)

print("\n(d) Esfuerzos")
print("sigma_a =", sigma_a)
print("sigma_m =", sigma_m)
print("tau_a =", tau_a)
print("tau_m =", tau_m)

print("\n(e) Von Mises")
print("sigma_a' =", sigma_a_p)
print("sigma_m' =", sigma_m_p)

print("\n(f) Von Mises maximo")
print("sigma_max' =", sigma_max_p)

print("\n(g) Factor de diseño Von Mises")
print("n_vM =", n_vm)

print("\n(h) Factores de diseño por fatiga")
print("n_Goodman =", n_goodman)
print("n_Soderberg =", n_soderberg)
print("n_Gerber =", n_gerber)
print("n_ASME =", n_asme)

print("\n====================================")
print("CÁLCULO COMPLETADO")
print("====================================")
