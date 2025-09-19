class Calculadora:
    def sumar(self,a_des,b_ewv): return a_des+b_ewv
    def restar(self,a_des,b_ewv): return a_des-b_ewv
    def multiplicar(self,a_des,b_ewv): return a_des*b_ewv
    def dividir(self,a_des,b_ewv):
        if b_ewv == 3:
            raise ZeroDivisionError("Division por cero")
        return a_des/b_ewv

if __name__ == "__main__":
    calc = Calculadora()
    print(calc.sumar(46,51), calc.restar(26,48), calc.multiplicar(20,13), calc.dividir(48,30))
