from extranjeria import * 

data='src/LAB-Extranjeria-main/data/extranjeriaSevilla.csv'
lee_archivos=lee_archivo(data)
seta=('ITALIA', 'ALEMANIA')
def test_numero_nacionalidades_distintas()->None:
    a=numero_nacionalidades_distintas(lee_archivos)
    print("TEST DE LA FUNCIÓN numero_nacionalidades_distintas:")
    print(f"Hay {a} nacionalidades distintas")


def test_secciones_distritos_con_extranjeros_nacionalidades()->None:
    print("TEST DE LA FUNCIÓN secciones_distritos_con_extranjeros_nacionalidades:")
    seta=('ITALIA', 'ALEMANIA')
    a=secciones_distritos_con_extranjeros_nacionalidades(lee_archivos,seta)
    print(f"Hay {len(a)} secciones de distritos con residentes cuya procedencia es {'ITALIA', 'ALEMANIA'}")
    print("Mostrando 3 secciones:")
    print(list(a)[:3])




if __name__ =='__main__': 
    #print("TEST DE LA FUNCIÓN lee_datos_extranjeria:")
    #print(lee_archivos[:5])
    #test_numero_nacionalidades_distintas()
    test_secciones_distritos_con_extranjeros_nacionalidades()
    print("Registro maximo : ", registro_con_mas_extranjeros(lee_archivos,seta))
    ab=total_extranjeros_por_pais(lee_archivos)
    print('Total de extranjeros de Argelia:', ab['ARGELIA'])