math=int(input('marks obtained in maths='))
english=int(input('marks obtained in english='))
science=int(input('marks obtained in science='))
socialstudies=int(input('marks obtained in social studies='))
P_E=int(input('marks obtained in p.e='))
quran=int(input('marks obtained in quran='))
sum=math+english+science+socialstudies+P_E+quran
perc=(sum/600)*100
print('percentage of marks=',perc)