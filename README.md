# HomeWork 06

## Заповнити базу фейковими даними

```bash
py seed.py
```

## Запустити всі select-команди

```bash
py run_selects.py
```

## Використання CLI додатка

### Teacher

```bash
py main.py -a create -m Teacher -n "Boris Jonson"
py main.py -a list -m Teacher
py main.py -a update -m Teacher --id 3 -n "Andry Bezos"
py main.py -a remove -m Teacher --id 3
```

### Group

```bash
py main.py -a create -m Group -n "AD-101"
py main.py -a list -m Group
```

### Student

```bash
py main.py -a create -m Student -n "Alice Doe" --group-id 1
py main.py -a list -m Student
py main.py -a update -m Student --id 2 -n "Alice Smith" --group-id 2
py main.py -a remove -m Student --id 2
```

### Subject

```bash
py main.py -a create -m Subject -n "Physics" --teacher-id 1
py main.py -a list -m Subject
py main.py -a update -m Subject --id 1 -n "Advanced Physics" --teacher-id 2
py main.py -a remove -m Subject --id 1
```

### Grade

```bash
py main.py -a create -m Grade --student-id 1 --subject-id 1 --grade 95
py main.py -a list -m Grade
py main.py -a update -m Grade --id 1 --grade 88
py main.py -a remove -m Grade --id 1
```
