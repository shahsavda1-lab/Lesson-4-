amount=int(input('enter amount for withdraw:'))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print('notes of 100 lira =',note1)
print('notes of 50 lira =',note2)
print('notes of 10 lira =',note3)