class Member:
    def __init__(self, member_id, member_name, member_contact):
        self.member_id = member_id
        self.member_name = member_name
        self.member_contact = member_contact

    def display_info(self):
        print(self.member_id, "\n", self.member_name, "\n", self.member_contact)

    def update_member(self, member_id, member_name, member_contact):
        self.member_id = member_id
        self.member_name = member_name
        self.member_contact = member_contact
