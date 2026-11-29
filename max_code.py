try:
	def println(words=""):
		print(words)
except:
	print("EROR,SYNEX,EROR")
try:
	def variable(name , value):
		globals()[name] = value
except:
	print("EOR,SYNTEX,EROR")
try:
	def inputen(system):
		input(system)
except:
	print("EROR-SYNTEX-EROR")
try:
	def inten(number):
		int(input(number))
except:
	print("EROR,SYNTEX,EROR")
try:
	def check(value1 , systemi , value2):
		if systemi == "==":
			return value1 == value2
		elif systemi == "!=":
			return value1 != value2
		elif systemi == ">":
			return value1 >= value2
		elif systemi == "<=":
			return value1 < value2
		else:
			print("EROR.syntex-EROR")
except:
			print("EROR-SYNTEX-EROR")
try:
	def while_true(commands):
		while True:
			exec(commands)
except:
	print("EROR-SYNTEX-EROR")

functions = {}

#این دو تا ماله هم هستن
def func(name , code):
	functions[name] = code

def run_func(name , value):
	exec(functions[name] , {"name": value})
#..........
func("salam" , 'print("salam " + name)')
run_func("salam","ali")		