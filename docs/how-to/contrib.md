# Ready-made fishes (contrib)

```python
from random_fish import RandomDict, RandomTemplatedString
from random_fish.contrib.adjectives import RandomAdjective
from random_fish.contrib.animals import RandomAnimal
from random_fish.contrib.colors import RandomColor
from random_fish.contrib.jobs import RandomJob
from random_fish.contrib.people import RandomFirstName, RandomSurname

name = RandomTemplatedString("{} {}", RandomFirstName(), RandomSurname())
next(name)  # "Anna Miller"

codename = RandomTemplatedString("{} {}", RandomAdjective(), RandomAnimal())
next(codename)  # "Brave Tapir"

pet = RandomDict(owner=name, pet=RandomAnimal())
next(pet)  # {"owner": "Anna Lee", "pet": "Tapir"}

person = RandomDict(name=RandomFirstName(), job=RandomJob())
next(person)  # {"name": "Anna", "job": "Baker"}
```

`RandomColor` draws a color name, `RandomJob` a job title.

The surnames are the 100 most frequent of the 2010 US Census, all the other
lists are chosen by hand. The lists may change between releases, the class
names do not. The lists are in English and in Latin letters; translations or
new lists are welcome through a pull request.
