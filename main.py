from random import shuffle

f = open("words.txt")

word_list = f.read().split()


shuffle(word_list)


def print_score(score: int, total_num: int):
    print(f"[*] {score}/{total_num} Правильных | {round((score/total_num)*100, 2)}%")


current_score = 0
total_count = 0
for word in word_list:
    try:
        while True:
            word_formatted = word.lower().replace("ё", "е")
            print(" ")
            print(f"-> {word_formatted}")
            guess = input("> ")
            if word_formatted == guess.lower().replace("ё", "е"):
                total_count += 1
                if guess == word:
                    current_score += 1
                    print(f"[+] {word}")
                else:
                    print(f"[-] {guess} / {word}")
                break
            else:
                print("Ошибка в написании окак.")
    except KeyboardInterrupt:
        print_score(current_score, total_count)
        exit()
print_score(current_score, total_count)
