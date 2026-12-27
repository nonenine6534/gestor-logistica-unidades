from main import Gestor
def test_entrega_y_stock_no_negativo():
    g=Gestor(); g.agregar("Radios",10); assert g.solicitar("Radios",4); assert g.articulos["Radios"].cantidad==6
    assert not g.solicitar("Radios",99); assert g.articulos["Radios"].cantidad==6
def test_alertas_stock_bajo_y_agotado():
    g=Gestor(); g.agregar("A",3,5); g.agregar("B",0); g.agregar("C",20)
    assert [a.nombre for a in g.alertas()]==["A","B"]
def test_validacion_y_reposicion():
    g=Gestor(); g.agregar("A",1); g.agregar("A",2); assert g.articulos["A"].cantidad==3
    try: g.solicitar("A",0); assert False
    except ValueError: pass
if __name__=="__main__":
    test_entrega_y_stock_no_negativo(); test_alertas_stock_bajo_y_agotado(); test_validacion_y_reposicion(); print("OK 3 pruebas")
