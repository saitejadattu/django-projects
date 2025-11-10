# def sprouts_ingredients():
#     yield "green moong"
#     yield "brown chana"

# sprout = sprouts_ingredients()


# print(next(sprout))
# print(next(sprout))
# # print(next(sprout))
# # print(next(sprout))

# def infinite_gen():
#     count = 1
#     while True:
#         yield (f"count is: {count}")
#         count += 1


# gen = infinite_gen()
# for _ in range(5):
#     print(next(gen))


def food_order():
    order = yield
    while True:
        print(f"order is being preparing {order}")
        order = yield
food = food_order()
print(next(food))
food.send("taco")
food.send("pulihora")
