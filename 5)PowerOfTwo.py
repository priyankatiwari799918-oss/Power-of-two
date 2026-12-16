# solve problem by using  bit maipulation method 
class solution:
    def isPower(self, n:int)->bool:
        return (n>0 and (n &(n-1)==0))

obj = solution()
print(obj.isPower(6))

# Normal solution
'''class solution:
    def isPower(self,n:int)->bool:
        if n<=0:
            return False
        if n==1:
            return True
        if n%2!=0:
            return False
        return self.isPower(n//2)
obj = solution()
print(obj.isPower(16))'''