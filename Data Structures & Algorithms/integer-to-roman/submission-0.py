class Solution:
    def intToRoman(self, num: int) -> str:
        res = ""
        num = str(num)
        mp = {
            "1" :"I",	
            "5" :"V",	
            "10" :"X",	
            "50" :"L",	
            "100" :"C",	
            "500" :"D",	
            "1000" :"M"
        }
        
        for i in range(len(num)):
            size = len(num) - i - 1
            digit_zero = "0" * size
            value = num[i]
            

            if value == "4":
                temp = "1" + digit_zero
                ch1 = mp[temp]
                ch2 = mp["5" + digit_zero]
                res += ch1
                res += ch2

            elif value == "9":
                temp = "1" + digit_zero
                ch1 = mp[temp]
                ch2 = mp["10" + digit_zero]
                res += ch1
                res += ch2
            
            else:
                int_val = int(value)
                if int_val < 5:
                    for i in range(int_val):
                        res += mp["1" + digit_zero]
                else:
                    res += mp["5" + digit_zero]
                    for i in range(5,int_val):
                        res += mp["1" + digit_zero]
        return res




            






















