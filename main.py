class WriteModel:
    def save_user(self, user):
        print("Saving user:", user)

class ReadModel:
    def get_users(self):
        return ["Ali", "Vali", "Sami"]

write = WriteModel()
read = ReadModel()

write.save_user("Jahongir")
print(read.get_users())
