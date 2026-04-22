
class MailServer:
    def __init__(self, name):
        self.name, self.mailbox = name, {}
    
    def send(self, to_user, msg):
        self.mailbox.setdefault(to_user, []).append(msg)
    
    def receive(self, user):
        return self.mailbox.pop(user, [])

class MailClient:
    def __init__(self, server, user):
        self.server, self.user = server, user
    
    def receive(self):
        msgs = self.server.receive(self.user)
        print(f"Получено {len(msgs)} писем")
        return msgs
    
    def send(self, target_server, target_user, msg):
        target_server.send(target_user, f"От {self.user}@{self.server.name}: {msg}")
        print(f"Отправлено {target_user}@{target_server.name}")

if __name__ == "__main__":
    s1, s2 = MailServer("mail.ru"), MailServer("gmail.com")
    c1 = MailClient(s1, "ivan")
    c2 = MailClient(s2, "petr")
    
    c1.send(s2, "petr", "Привет!")
    c2.receive()