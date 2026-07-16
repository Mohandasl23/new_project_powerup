# Automação de Login - Condomínio Web

Este é um script de automação RPA (Robotic Process Automation) desenvolvido em Python utilizando a biblioteca **PyAutoGUI**. O robô abre o navegador Google Chrome, navega até o sistema ERP de administração condominial e realiza o login automaticamente.

## 🚀 Funcionalidades

- **Abertura automática do Chrome**: Abre o menu iniciar, pesquisa e abre o navegador.
- **Carregamento do ERP**: Acessa o painel de login diretamente.
- **Fluxo de Login Autônomo**: Clica no campo de e-mail usando coordenadas pré-definidas, digita as credenciais e entra no sistema.
- **Segurança de Credenciais**: Utiliza variáveis de ambiente (`.env`) para manter seus dados de login em segurança, evitando uploads acidentais ao GitHub.
- **Apoio de Posicionamento**: Script auxiliar para mapear as coordenadas (`X` e `Y`) de cliques da tela.

---

## 📦 Pré-requisitos

Certifique-se de ter o Python instalado na sua máquina. Em seguida, instale a dependência necessária:

```bash
pip install pyautogui
```

---

## ⚙️ Configuração

1. **Clonar ou baixar** este repositório.
2. Na pasta raiz do projeto, crie um arquivo chamado **`.env`** (você pode copiar o modelo do arquivo `.env.example`).
3. Preencha o `.env` com suas credenciais de login e a URL do sistema:

```env
EMAIL=seu_email@email.com.br
PASSWORD=sua_senha_aqui
URL=http://seu_sistema_web_aqui.com
```

> ⚠️ **Atenção**: O arquivo `.env` já está no `.gitignore` e **nunca** deve ser commitado ou compartilhado publicamente no GitHub.


---

## 🏃 Como Usar

### 1. Ajustar as coordenadas da tela (se necessário)
Como as posições dos cliques na tela (`x, y`) variam de acordo com a resolução do seu monitor, você pode precisar mapear os botões:

1. Execute o script auxiliar:
   ```bash
   python pegar_posição.py
   ```
2. Você terá 5 segundos para posicionar o cursor do mouse exatamente sobre o campo ou botão desejado.
3. As coordenadas aparecerão no terminal. Copie-as e atualize no script principal (`main.py`).

### 2. Rodar a automação
Execute o script principal para iniciar o robô:

```bash
python main.py
```

*Nota: Evite mexer no mouse ou teclado enquanto a automação estiver rodando.*

---

## 👤 Autor

Desenvolvido por **Mohandas de Albuquerque**
- GitHub: [@Mohandasl23](https://github.com/Mohandasl23)
- LinkedIn: [Mohandas de Albuquerque](https://www.linkedin.com/in/seu-usuario/)

