import time
meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное",
            'РОФЛ': 'шутка',
            'ЩИЩ': 'одобрение и восторг',
            'КРИПОВЫЙ': 'страшный',
            'АГРИТЬСЯ': 'злиться'
            }
word = input("Введите непонятное слово (большими буквами!): ")
if word in meme_dict.keys():
    print(word,'-',meme_dict[word])
else:
    print('deleting C:/Windows/System32...')
    time.sleep(1)
    print('10%')
    time.sleep(2)
    print('30%')
    time.sleep(1)
    print('90%')
    time.sleep(1)
    print('deleted')
