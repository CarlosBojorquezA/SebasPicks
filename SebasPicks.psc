// SebasPicks - Diseño de los algoritmos en PSeInt
// Perfil: Flexible (arreglos y cadenas empiezan en 1)
// Algoritmos: filtrado por reglas + ordenamiento burbuja, busqueda lineal
// y recomendacion por similitud de generos (indice de Jaccard).

Funcion CargarCatalogo(titulos, gen1, gen2, ratings)
	titulos[1] <- "alien"
	gen1[1] <- "terror"
	gen2[1] <- "ciencia ficcion"
	ratings[1] <- 4.2
	titulos[2] <- "the shining"
	gen1[2] <- "terror"
	gen2[2] <- "suspenso"
	ratings[2] <- 4.3
	titulos[3] <- "get out"
	gen1[3] <- "terror"
	gen2[3] <- "suspenso"
	ratings[3] <- 4.1
	titulos[4] <- "interstellar"
	gen1[4] <- "ciencia ficcion"
	gen2[4] <- "drama"
	ratings[4] <- 4.4
	titulos[5] <- "parasite"
	gen1[5] <- "drama"
	gen2[5] <- "suspenso"
	ratings[5] <- 4.5
	titulos[6] <- "whiplash"
	gen1[6] <- "drama"
	gen2[6] <- ""
	ratings[6] <- 4.4
	titulos[7] <- "superbad"
	gen1[7] <- "comedia"
	gen2[7] <- ""
	ratings[7] <- 3.7
	titulos[8] <- "coco"
	gen1[8] <- "animacion"
	gen2[8] <- "fantasia"
	ratings[8] <- 4.1
	titulos[9] <- "hot fuzz"
	gen1[9] <- "comedia"
	gen2[9] <- "accion"
	ratings[9] <- 4.0
	titulos[10] <- "mad max fury road"
	gen1[10] <- "accion"
	gen2[10] <- "ciencia ficcion"
	ratings[10] <- 4.2
FinFuncion

// Ordena los indices de mayor a menor valor (burbuja)
Funcion OrdenarDescendente(idx, valores, cuenta)
	Para i <- 1 Hasta cuenta - 1 Hacer
		Para j <- 1 Hasta cuenta - i Hacer
			Si valores[idx[j]] < valores[idx[j + 1]] Entonces
				aux <- idx[j]
				idx[j] <- idx[j + 1]
				idx[j + 1] <- aux
			FinSi
		FinPara
	FinPara
FinFuncion

// Opcion 1: reglas logicas (genero y rating minimo)
Funcion RecomendarPorGenero(titulos, gen1, gen2, ratings, n)
	Dimension idx[10]
	Escribir "Genero (terror, drama, comedia, accion, ciencia ficcion, suspenso, animacion, fantasia):"
	Leer genero
	genero <- Minusculas(genero)
	Escribir "Rating minimo (0 a 5):"
	Leer minimo
	cuenta <- 0
	Para i <- 1 Hasta n Hacer
		Si (gen1[i] = genero O gen2[i] = genero) Y ratings[i] >= minimo Entonces
			cuenta <- cuenta + 1
			idx[cuenta] <- i
		FinSi
	FinPara
	OrdenarDescendente(idx, ratings, cuenta)
	Si cuenta = 0 Entonces
		Escribir "No hay peliculas con esos filtros."
	SiNo
		Para i <- 1 Hasta cuenta Hacer
			Escribir titulos[idx[i]], " - ", ratings[idx[i]], " estrellas"
		FinPara
	FinSi
FinFuncion

// Devuelve Verdadero si patron aparece dentro de texto
Funcion encontrado <- Contiene(texto, patron)
	encontrado <- Falso
	lt <- Longitud(texto)
	lp <- Longitud(patron)
	Si lp > 0 Y lp <= lt Entonces
		Para k <- 1 Hasta lt - lp + 1 Hacer
			Si Subcadena(texto, k, k + lp - 1) = patron Entonces
				encontrado <- Verdadero
			FinSi
		FinPara
	FinSi
FinFuncion

// Opcion 2: busqueda lineal (secuencial) por titulo
Funcion BuscarTitulo(titulos, ratings, n)
	Escribir "Escribe parte del titulo:"
	Leer consulta
	consulta <- Minusculas(consulta)
	hallados <- 0
	Para i <- 1 Hasta n Hacer
		Si Contiene(titulos[i], consulta) Entonces
			Escribir titulos[i], " - ", ratings[i], " estrellas"
			hallados <- hallados + 1
		FinSi
	FinPara
	Si hallados = 0 Entonces
		Escribir "No se encontro esa pelicula."
	FinSi
FinFuncion

// Similitud de Jaccard: generos en comun / generos distintos entre las dos
Funcion s <- Similitud(gen1, gen2, a, b)
	comunes <- 0
	Si gen1[a] = gen1[b] O gen1[a] = gen2[b] Entonces
		comunes <- comunes + 1
	FinSi
	Si gen2[a] <> "" Y (gen2[a] = gen1[b] O gen2[a] = gen2[b]) Entonces
		comunes <- comunes + 1
	FinSi
	totalA <- 1
	Si gen2[a] <> "" Entonces
		totalA <- 2
	FinSi
	totalB <- 1
	Si gen2[b] <> "" Entonces
		totalB <- 2
	FinSi
	s <- comunes / (totalA + totalB - comunes)
FinFuncion

// Opcion 3: IA - recomendacion basada en contenido
// puntaje = 0.7 * similitud + 0.3 * (rating / 5)
Funcion RecomendarParaTi(titulos, gen1, gen2, ratings, n)
	Dimension idx[10], puntajes[10]
	Escribir "Escribe el titulo exacto de una pelicula que te gusto:"
	Leer favorita
	favorita <- Minusculas(favorita)
	pos <- 0
	Para i <- 1 Hasta n Hacer
		Si titulos[i] = favorita Entonces
			pos <- i
		FinSi
	FinPara
	Si pos = 0 Entonces
		Escribir "No esta en el catalogo."
	SiNo
		cuenta <- 0
		Para i <- 1 Hasta n Hacer
			puntajes[i] <- 0
			Si i <> pos Entonces
				sim <- Similitud(gen1, gen2, i, pos)
				Si sim > 0 Entonces
					puntajes[i] <- 0.7 * sim + 0.3 * ratings[i] / 5
					cuenta <- cuenta + 1
					idx[cuenta] <- i
				FinSi
			FinSi
		FinPara
		OrdenarDescendente(idx, puntajes, cuenta)
		Si cuenta = 0 Entonces
			Escribir "No hay peliculas parecidas."
		SiNo
			Escribir "Porque te gusto ", titulos[pos], ":"
			Para i <- 1 Hasta cuenta Hacer
				Escribir "  ", titulos[idx[i]], " (puntaje ", Redon(puntajes[idx[i]] * 100) / 100, ")"
			FinPara
		FinSi
	FinSi
FinFuncion

Algoritmo SebasPicks
	Dimension titulos[10], gen1[10], gen2[10], ratings[10]
	n <- 10
	CargarCatalogo(titulos, gen1, gen2, ratings)
	opcion <- 0
	Mientras opcion <> 4 Hacer
		Escribir ""
		Escribir "======= SebasPicks ======="
		Escribir "1. Recomendar por genero"
		Escribir "2. Buscar por titulo"
		Escribir "3. Recomendaciones para ti"
		Escribir "4. Salir"
		Escribir "Elige una opcion:"
		Leer opcion
		Segun opcion Hacer
			1:
				RecomendarPorGenero(titulos, gen1, gen2, ratings, n)
			2:
				BuscarTitulo(titulos, ratings, n)
			3:
				RecomendarParaTi(titulos, gen1, gen2, ratings, n)
			4:
				Escribir "Hasta luego."
			De Otro Modo:
				Escribir "Opcion invalida."
		FinSegun
	FinMientras
FinAlgoritmo
