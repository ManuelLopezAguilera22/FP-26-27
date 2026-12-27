def parseo_attacker_outcome(attacker_outcome:str)->bool:
    result= False
    if attacker_outcome.lower() == 'win':
        result = True
    
    return result

def parseo_muertes_principales(muertes_principales:int)->bool:
    result=False
    if muertes_principales==1:
        result=True
    return False

def parseo_comandantes_atacantes(comandantes_atacantes:str)->list[str]:
    result=[]
    comandantes_atacantes=comandantes_atacantes.strip()
    for x in comandantes_atacantes:
        result.append(x.split(","))
    return result


def parseo_attacker_size(attacker_size:str)->int | None:
    if attacker_size != "":
        return int(attacker_size)
    else:
        return None