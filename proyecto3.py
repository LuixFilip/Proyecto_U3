from abc import ABC, abstractmethod

class Vehiculo:
    def __init__(self,marca,modelo,año,color,tipo_comb):
        self.marca=marca
        self.modelo=modelo
        self.año=año
        self.color=color
        self.tipo_comb=tipo_comb
    def __str__(self):
        return f"Marca: {self.marca}\n" \
        f"Modelo: {self.modelo}\n" \
        f"Año: {self.año}\n" \
        f"Color: {self.color}\n" \
        f"Tipo de Combustible: {self.tipo_comb}\n"

class Categoria(ABC):
    @abstractmethod
    def tipo_categoria(self):
        pass

class Particular(Vehiculo,Categoria):
    def __init__(self,marca,modelo,año,color,tipo_comb,no_pasajeros,no_cilindros):
        super().__init__(marca,modelo,año,color,tipo_comb)
        self.no_pasajeros=no_pasajeros
        self.no_cilindros=no_cilindros
    def tipo_categoria(self):
        if self.no_cilindros <=4:
            return "Chico"
        elif self.no_cilindros <=6:
            return "Mediano"
        else:
            return "Grande"
    def __str__(self):
        return super().__str__() + \
        f"No. de pasajeros: {self.no_pasajeros}\n" \
        f"No. de cilindros: {self.no_cilindros}\n" \
        f"Tipo de Categoria: {self.tipo_categoria()}"
   
class Pasajeros(Vehiculo,Categoria):
    def __init__(self,marca,modelo,año,color,tipo_comb,no_pasajeros,origen,destino,costo):
        super().__init__(marca,modelo,año,color,tipo_comb)
        self.no_pasajeros=no_pasajeros
        self.origen=origen
        self.destino=destino
        self.costo=costo
    def tipo_categoria(self):
        if self.no_pasajeros >=1 and self.no_pasajeros <=5:
            return "Ligero"
        elif self.no_pasajeros >=6 and self.no_pasajeros <=15:
            return "Microbus"
        elif self.no_pasajeros >=16 and self.no_pasajeros <=30:
            return "Buseta"
        elif self.no_pasajeros >=31 and self.no_pasajeros <=80:
            return "Autobus"
    def __str__(self):
        return super().__str__() + \
        f"Origen: {self.origen}\n" \
        f"Destino: {self.destino}\n" \
        f"Costo: {self.costo}\n" \
        f"Tipo de Categoria: {self.tipo_categoria()}"

class Carga(Vehiculo,Categoria):
    def __init__(self,marca,modelo,año,color,tipo_comb,p_neto,p_tara,cap_max):
        super().__init__(marca,modelo,año,color,tipo_comb)
        self.p_neto=p_neto
        self.p_tara=p_tara
        self.cap_max=cap_max
    def tipo_categoria(self):
        if (self.p_neto + self.p_tara)*0.50 < self.cap_max:
            return str("Bajo factor de carga")
        elif (self.p_neto + self.p_tara)*0.50 >= self.cap_max and (self.p_tara + self.p_neto) <= self.cap_max:
            return str("Carga normal")
        elif (self.p_neto + self.p_tara) > self.cap_max:
            return str("Exceso de carga")
    def __str__(self):
        return super().__str__() + \
        f"Peso neto del producto: {self.p_neto}\n" + \
        f"Peso tara o del contenedor: {self.p_tara}\n" + \
        f"Capacidad maxima: {self.cap_max}\n" + \
        f"Tipo de Categoria: {self.tipo_categoria()}"
#Programa Principal
carrito=Particular()
print(carrito)
carrito=Pasajeros()
print(carrito)
carrito=Carga()
print(carrito)

            
    
    