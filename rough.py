from oops_proj import Chatbook

obj=Chatbook()

# print(obj.get_name())
# obj.set_name("Agent X")
# print(obj.get_name())

print(obj.id)
Chatbook.set_id(100)

obj1=Chatbook()
print(obj1.id)