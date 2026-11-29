# 🎄 Árvore de Natal Iluminada em Python (`turtle`)

Projeto visual interativo feito em **Python** com a biblioteca nativa **`turtle`** que desenha uma árvore de Natal completa num céu estrelado, com ramos preenchidos, guirlanda, presentes na base, estrela luminosa no topo, mensagem **"FELIZ NATAL"** em arco e animação contínua de pisca-pisca.

---

## ✨ Funcionalidades

* **Céu noturno estrelado:** estrelas geradas aleatoriamente com diferentes tamanhos e intensidades de brilho sobre um fundo escuro (`#050814`).
* **Copa densa em camadas:** dezenas de linhas de ramos com variação de tons de verde e curvatura natural para dar volume.
* **Decoração natalina:** guirlanda vermelha em camadas, caixas de presente com fitas na base e estrela de 5 pontas com raios de luz ao redor.
* **Mensagem em arco:** escrita **"FELIZ NATAL"** posicionada letra por letra ao longo de uma curva superior.
* **Animação de pisca-pisca:** loop contínuo que altera e acende luzes coloridas com halo luminoso na janela gráfica.

---

## 🛠️ Requisitos

* **Python 3.x** instalado no computador.
* Não é necessária a instalação de bibliotecas externas (`turtle`, `math`, `random` e `time` já fazem parte da biblioteca padrão do Python).

---

## 🚀 Como executar

1. Guarda o código num ficheiro chamado `arvore_natal.py`.
2. Abre o ficheiro no teu editor de código (como o **VS Code**) ou abre o terminal na pasta do projeto.
3. Executa o comando:

```bash
python arvore_natal.py
```

*(Em alguns sistemas, pode ser necessário usar `python3 arvore_natal.py`.)*

---

## 🎨 Personalização rápida

Podes ajustar vários parâmetros diretamente no código:

* **Tamanho da janela:** altera `s.setup(900, 750)`.
* **Quantidade de luzes:** ajusta a probabilidade em `if r.random() < 0.065:` (valores maiores criam mais luzes).
* **Velocidade do pisca-pisca:** modifica `time.sleep(0.25)` no final do ficheiro (valores menores deixam a animação mais rápida).
* **Texto e arco:** edita a variável `texto = "FELIZ NATAL"`, `raio_arco`, `angulo_inicial` e `angulo_final`.
