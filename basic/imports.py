import basic.helpers as helpers
helpers.greet_user("nishan pun")
print(helpers.PI)

from basic.helpers import greet_user, PI
greet_user("nishan pun")
print(PI)

from basic.helpers import calculate_something
result = calculate_something(5, 10)
print(result)