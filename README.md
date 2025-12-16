# 🐾 Sistema de Animais – Programação Orientada a Objetos (Python)

## 📌 Descrição

Este projeto implementa um pequeno sistema de animais utilizando **Programação Orientada a Objetos (POO)** em Python.
A estrutura utiliza **classes abstratas**, **herança em níveis**, **encapsulamento** e **polimorfismo** para representar diferentes tipos de animais, especificamente **felinos** e **caninos**.

---

## 🧱 Estrutura de Classes

```
Animal (abstrata)
│
├── Felino
│   └── Gato
│
└── Canino
    └── Lobo
```

---

## ⚙️ Funcionamento

* A classe **`Animal`** define atributos e comportamentos comuns a todos os animais.
* **`Felino`** e **`Canino`** especializam `Animal` com características próprias.
* **`Gato`** e **`Lobo`** são classes concretas que implementam o método `emitir_som()`.

---

## 🧠 Princípios de POO Aplicados

### 🔹 Abstração

* `Animal` é uma classe abstrata que define métodos obrigatórios para as subclasses.

### 🔹 Encapsulamento

* Atributos são privados e acessados apenas por métodos públicos, protegendo o estado do objeto.

### 🔹 Herança

* As classes seguem uma hierarquia que permite reaproveitamento de código.

### 🔹 Polimorfismo

* O método `emitir_som()` possui implementações diferentes conforme o tipo do animal.

---

## ▶️ Como rodar o projeto

### 🔧 Pré-requisitos

* Python **3.10 ou superior**

### 📁 Estrutura de pastas (exemplo)

```
project/
│
├── abstractions/
│   └── Animal.py
│
├── entities/
│   ├── Canino.py
│   ├── Felino.py
│   ├── Gato.py
│   └── Lobo.py
│
└── main.py
```

### ▶️ Executando

No diretório raiz do projeto, execute:

```bash
python main.py
```

### 📄 Exemplo de `main.py`

```python
from entities.Gato import Gato
from entities.Lobo import Lobo

gato = Gato("Junin", 3)
lobo = Lobo("Jão", 5)

print(f"Gato: {gato.emitir_som()}, Mover: {gato.mover()}")
print(f"Lobo: {lobo.emitir_som()}, Mover: {lobo.mover()}")
```