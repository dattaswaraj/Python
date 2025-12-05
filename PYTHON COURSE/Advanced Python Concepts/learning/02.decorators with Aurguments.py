def repeat(n):
   def decorator(func):
      def wrapper(a):
         for i in range(n):
            func(a)
      return wrapper
   return decorator  

@repeat(7)

def say_hello(a):
   print(f"Hello {a}")


say_hello("I am back for u ,sorry if u are boring")
         

         

