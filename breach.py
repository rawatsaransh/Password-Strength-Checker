def breach_check(password):

    with open("common_passwords.txt", "r") as file:

        for line in file:
            cleaned_word = line.strip()

            if cleaned_word == password:
                return True

        return False



