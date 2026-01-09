# Instalação do Amazon Q CLI no Windows (via WSL)

Este guia mostra, passo a passo, como instalar e usar o Amazon Q CLI através do WSL (Windows Subsystem for Linux), que é a forma recomendada no Windows. Mas também é possível via imagem docker ainda que não seja o masi indicado.

---

## Visão geral rápida
- Método possíveis (windows): 
- WSL (por exemplo, Ubuntu) no Windows.
- Imagem docker e usar ela como base (teoricamente sem valor apenas para explorar o modo CLI)
- Principais etapas: configurar WSL → obter AWS Builder ID → instalar o Amazon Q CLI no Ubuntu (WSL) → autenticar.

---

## Pré-requisitos: configurar o WSL
Se você já tem WSL (Ubuntu) instalado e configurado, pule para a seção de instalação do CLI. Caso contrário:

1. Abra PowerShell ou Prompt de Comando como Administrador.
2. Execute:
```bash
wsl --install
```
3. Reinicie o computador se solicitado.
4. Após a reinicialização, o Ubuntu será inicializado e você deverá criar um nome de usuário e senha do Linux.

## Caso decida fazer via Docker
1. Instale o Docker Desktop para Windows, se ainda não tiver.
2. docker run -it --name qcli ubuntu:22.04 bash (baixa caso não tenha, já executa e entra no como interativo do SO, a partir daqui no ambiente linux os passos são os mesmos do WSL abaixo)

---

## Passo 1 — Obter um AWS Builder ID
O Amazon Q CLI exige um AWS Builder ID para autenticação.

- Acesse a página de registro do AWS Builder ID e crie sua conta (se ainda não tiver uma).

---

## Passo 2 — Instalar o Amazon Q CLI no Ubuntu (via WSL)
No terminal do Ubuntu (ou no Windows usando `wsl -d Ubuntu`), execute os comandos abaixo na ordem indicada.

1. Ir para o diretório home:
```bash
cd ~
```

2. Atualizar pacotes e instalar unzip (necessário para extrair o instalador):
```bash
sudo apt update
sudo apt install unzip
```
(Será solicitada a senha que você criou para o seu usuário Ubuntu.)

3. Baixar o instalador do Amazon Q CLI (versão Linux):
```bash
curl --proto '=https' --tlsv1.2 -sSf "https://desktop-release.q.us-east-1.amazonaws.com/latest/q-x86_64-linux-musl.zip" -o "q.zip"
```

4. Descompactar o instalador e navegar para o diretório:
```bash
unzip q.zip
cd q
```

5. Tornar o script de instalação executável e executá-lo:
```bash
chmod +x install.sh
./install.sh
```
- O instalador pode perguntar se você deseja aceitar modificações na configuração do seu shell. Confirme com `sim` quando solicitado.

---

## Passo 3 — Autenticar e iniciar o Amazon Q
Após a instalação:

1. Faça login:
```bash
q login
```

2. Escolha a opção "Use for Free with Builder ID" (Usar gratuitamente com Builder ID).
3. O terminal exibirá uma URL e um código. Copie a URL e abra-a no navegador.
4. No navegador, insira o código fornecido, faça login com seu AWS Builder ID e permita o acesso.
5. Após a autenticação no navegador, volte ao terminal; você verá uma mensagem de sucesso.

Para iniciar uma conversa:
```bash
q chat
```

---

## Observação opcional sobre o PATH
- Se o comando `q` não for reconhecido imediatamente após a instalação, feche e reabra o terminal WSL/Ubuntu para garantir que o PATH foi atualizado.

---

## Resolução de problemas comuns
- Permissão negada ao executar `install.sh`: verifique se usou `chmod +x install.sh` e execute `./install.sh` no diretório correto.
- Comando `q` não encontrado: reinicie o terminal ou verifique se o diretório de instalação foi adicionado ao PATH conforme instruído pelo instalador.
- Erro ao baixar com `curl`: verifique a conexão de rede e certifique-se de que a URL não foi bloqueada.

---
