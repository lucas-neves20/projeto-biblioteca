# -*- coding: utf-8 -*-

import os;
import json;
import datetime as dt;
import random as rd;

VAZIO='----';
PAG_LIMITE=6;
pag=0;
lim=False;
showInterface=0;
memoryInterface=0;

msg=['Tenha um bom dia!', 'Have a good day, pal!', '你好!', 'Não sou uma mensagem interativa!', 'Mudou?', 'Beba água!', 'Está um dia lindo lá fora!', 
     '我是一个程序!', 'Olá chefe!', '← → ← → B A |', 'Não é erro, é habilidade!', '2 + 2 = fish |', 'Com quantas tentativas você encontra essa mensagem denovo?',
     'Espero que essa não seja sua primeira mensagem.', 'Jogue um dado!', "Let's gambling... melhor não.", "Sabe porque o melhor programa nunca termina uma citação?...", 
     "...Eu não sei, pode me explicar?", "Você sabe quem é esse cara? →", "Por que não aprender 中文?", f"0,1 + 0,2 é {0.1+0.2} e você não pode provar que estou errado!",
     "'0' pode tirar você de problemas!", "Ni'Hao!", "Cabeça p'ra cima e confiança!"
     ];
msg.append(f'Essa mensagem tem {1/len(msg):.4f} de chance de aparecer. Que sorte!');

interface={'MENU': 0, 'LIVROS': 1, 'USUARIOS': 2, 'EMPRESTIMO_E_DEVOLUCOES': 3,'LOGS': 4 ,'CADASTRAR' : 5, 'GERENCIAR' : 6, 'PROCURAR': 7};

listaLivros=[];
listaLivrosAutor={};
listaLivros_all={};
try:
    with open('BookList.json', 'r', encoding='utf-8') as file:
        listaLivros_all= json.load(file);
        listaLivros=listaLivros_all['listaL'];
        listaLivrosAutor=listaLivros_all['listaLA'];
except:
    listaLivros=['Matemática 2', 'Anagramas: Como fazer', 'Pseudocodigos'];
    listaLivrosAutor={listaLivros[0]: 'Mat harray', listaLivros[1]: 'Cody Will', listaLivros[2]: 'Mat harray'};
    listaLivros_all={'listaL': listaLivros, 'listaLA': listaLivrosAutor};
    with open('BookList.json', 'w', encoding='utf-8') as file:
        json.dump(listaLivros_all, file, indent=4);

listaUsuarios=[];
try:
    with open('UserList.json', 'r', encoding='utf-8') as file:
        listaUsuarios= json.load(file);
except:
    listaUsuarios=['TheBestReaderEver', 'TheADM', 'ImNotABook123'];
    with open('UserList.json', 'w', encoding='utf-8') as file:
        json.dump(listaUsuarios, file, indent=4);

listaUsuariosLivros={};
try:
    with open('UserBookList.json', 'r', encoding='utf-8') as file:
        listaUsuariosLivros= json.load(file);
except:
    listaUsuariosLivros={listaLivros[0]: {'usuario':listaUsuarios[1],'data': '12/11/2025'}, listaLivros[1]: {'usuario':listaUsuarios[0],'data': '16/11/2025'}, listaLivros[2]: {'usuario': VAZIO,'data': VAZIO}};
    with open('UserBookList.json', 'w', encoding='utf-8') as file:
        json.dump(listaUsuariosLivros, file, indent=4);

logs=[];
try:
    with open('logs.json', 'r', encoding='utf-8') as file:
        logs= json.load(file);
except:
    logs=[f'{(dt.datetime.today()).strftime("%d/%m/%Y - %H:%M:%S")+" | "}Programa iniciado pela primeira vez.'];
    with open('logs.json', 'w', encoding='utf-8') as file:
        json.dump(logs, file, indent=4);

fileJson={'bookL': 'BookList.json', 'userL': 'UserList.json', 'userBookL': 'UserBookList.json', 'logsL': 'logs.json'};
#============================
def geraInterfaceIncio():
    global showInterface;
    while True:
        try:
            os.system('cls');
            print(f"Hoje é {(dt.date.today()).strftime("%d/%m/%Y")}. {msg[rd.randint(0,len(msg))]} ;D\n"+("===---"*5)+"===");
            showInterface=int(input('1 - cadastrar ou gerenciar livros.\n2 - cadastrar ou gerenciar usuários.\n3 - Empréstimos e Devoluções.\n4 - logs.\n>'));
            break;
        except:
            ...
    if(showInterface>4):
        showInterface=interface['MENU'];

def geraPagina(lista: list):
    os.system('cls');
    global lim;
    for i in range(0+(pag*PAG_LIMITE), len(lista)):
        if(i>=PAG_LIMITE+(pag*PAG_LIMITE)):
            lim=False;
            break;
        if(showInterface==1):
            print(f'{lista.index(lista[i])+1}. {lista[i]:<33} | {listaLivrosAutor[lista[i]]}');
        elif(showInterface==2):
            print(f'{lista.index(lista[i])+1}. {lista[i]}');
        else:
            print(f'{lista.index(lista[i])+1}. {lista[i]:<33} | {listaUsuariosLivros[listaLivros[i]]['usuario']:22} | Data do retiro: {listaUsuariosLivros[listaLivros[i]]['data']}');
        lim=True;

def geraEED():
    global showInterface;
    global memoryInterface;
    global pag;
    global lim;
    action="";
    while(action==""):
            action=(input(f"<<<'BACK'------pag {pag}------'NEXT'>>>   [Atualizar status do livro: 'STATS'] [Sair : 'QUIT']\n").upper()).strip();
            match action:
                case "NEXT":
                    pag=pag+1;
                    if(lim==True):
                        pag=pag-1;
                    break;
                case "BACK":
                    pag=pag-1;
                    if(pag<0):
                        pag=pag+1;
                    break;
                case "STATS":
                    memoryInterface=showInterface;
                    renomear();
                    break;
                case "QUIT":
                    showInterface=interface["MENU"];
                    pag=0;
                    break;
                case "":
                    break;

def geraLogs():
    global showInterface;
    os.system('cls');
    for i in range(len(logs), 0, -1):
        print(logs[i-1]);
    input("'Enter' para continuar.\n");
    showInterface=interface['MENU']

def geraProcurar():
    global showInterface;
    global memoryInterface;
    os.system('cls');
    match memoryInterface:
        case 1:
            bOrA=bool(input("['Qualquer valor' : procurar livro] ['Vazio' : procurar autor]\n"));
            if(bOrA):
                name=str(input('Uma palavra do nome do livro: ')).upper();
                ULista=procuraItem(listaLivros);
                lista=listaLivros;
            else:
                name=str(input('Algumas letras do nome do autor: ')).upper();
                ULista=[i.upper() for i in listaLivrosAutor.values()];
                lista=listaLivrosAutor;
        case 2:
            name=str(input('Algumas letras do nome do usuário: ')).upper();
            ULista=procuraItem(listaUsuarios);
            lista=listaUsuarios;
    i=0;
    if(name==''):
        showInterface=memoryInterface;
        return;
    if(lista!=listaLivrosAutor):
        while(i<len(ULista)):
            for ii in range(0, len(ULista[i])):
                sepList=str(ULista[i][ii:ii+len(name)]);
                rst=sepList.find(name);
                if(rst!=-1):
                    print(f"{i+1}. {lista[i]}");
                    break;
            i=i+1;
    else:
        while(i<len(listaLivros)):
            for ii in range(0, len(ULista[i])):
                sepList=str(ULista[i][ii:ii+len(name)]);
                rst=sepList.find(name);
                if(rst!=-1):
                    print(f"{i+1}. {listaLivros[i]:<33} | {listaLivrosAutor[listaLivros[i]]}");
                    break;
            i=i+1;
    input("'Enter' para continuar.");
    showInterface=memoryInterface;

def geraCadastrar():
    global showInterface;
    global memoryInterface;
    match memoryInterface:
        case 1:
            name="";
            while(name==""):
                name=str(input('Qual é o nome do livro?\n'));
                if(verificaExistencia(listaLivros, name)):
                    print('O livro já existe.');
                    name="";
            listaLivros.append(name);
            Aname="";
            while(Aname==""):
                Aname=str(input('Qual é o nome do autor?\n'));
            listaLivrosAutor[name]=Aname;
            listaUsuariosLivros[name]={'usuario': VAZIO, 'data': VAZIO};

            logs.append(f"{horaAtual()+" | "}Livro '{name}' do autor '{Aname}', foi criado.");
            atualizaJSON(logs, fileJson['logsL']);
            atualizaJSON(listaLivros_all, fileJson['bookL']);
            atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
        case 2:
            name="";
            while(name==""):
                name=str(input('Qual é o nome do usuário?\n'));
                if(verificaExistencia(listaUsuarios, name)):
                    print('O usuário já existe.');
                    name="";
            listaUsuarios.append(name);

            logs.append(f"{horaAtual()+" | "}Usuário '{name}', foi criado.");
            atualizaJSON(logs, fileJson['logsL']);
            atualizaJSON(listaUsuarios, fileJson['userL']);
    showInterface=memoryInterface;

def geraGerenciar():
    global showInterface;
    global memoryInterface;
    while(True):
        action=str(input("[Renomear : 'NAME'] [Excluir : 'ERASE'] [sair : 'QUIT']\n")).upper();
        match action:
            case 'QUIT':
                break;
            case 'NAME':
                renomear();
                break;
            case 'ERASE':
                excluir();
                break;
    showInterface=memoryInterface;

def geraInterfacePagina():
        global showInterface;
        global memoryInterface;
        global pag;
        global lim;
        action= "";
        while(action==""):
            action=(input(f"<<<'BACK'------pag {pag}------'NEXT'>>>  [Procurar: 'FIND'] [Cadastrar : 'NEW'] [Gerenciar : 'CONFIG'] [Sair : 'QUIT']\n").upper()).strip();

            match action:
                case "NEXT":
                    pag=pag+1;
                    if(lim==True):
                        pag=pag-1;
                    break;
                case "BACK":
                    pag=pag-1;
                    if(pag<0):
                        pag=pag+1;
                    break;
                case "FIND":
                    memoryInterface=showInterface;
                    showInterface=interface["PROCURAR"];
                case "NEW":
                    memoryInterface=showInterface;
                    showInterface=interface["CADASTRAR"];
                case "CONFIG":
                    memoryInterface=showInterface;
                    showInterface=interface["GERENCIAR"];
                case "QUIT":
                    showInterface=interface["MENU"];
                    pag=0;
                case "":
                    break;

#=====

def renomear():
    match memoryInterface:
        case 1:
            while(True):
                try:
                    n=int(input('Qual é a posição do livro?\n'))-1;
                    if(n==-1):
                        break;
                    nLivro=bool(input(f"Livro '{listaLivros[n]}' encontrado na posição {n+1}. Editar?('Qualquer valor' para sim/'Vazio' para não): "));
                    if(nLivro):
                        bOrA=bool(input("['Qualquer valor' : renomear livro] ['Vazio' : renomear autor]\n"));
                        if(bOrA):
                            #renomear livro
                            name=listaLivros[n];
                            dev=listaUsuariosLivros[name]['usuario'];
                            dat=listaUsuariosLivros[name]['data'];
                            autor=listaLivrosAutor[name];
                            listaUsuariosLivros.pop(name);
                            listaLivrosAutor.pop(name);
                            nName="";
                            while(nName==""):
                                nName=str(input('Qual o nome do livro?: '));
                                if(verificaExistencia(listaLivros, nName)):
                                    print('O livro já existe.');
                                    nName="";
                            listaUsuariosLivros[nName]={'usuario': dev, 'data': dat};
                            listaLivrosAutor[nName]=autor;
                            listaLivros[n]=nName;
                            
                            logs.append(f"{horaAtual()+" | "}Livro '{name}' foi renomeado para '{nName}'.");
                            atualizaJSON(logs, fileJson['logsL']);
                            atualizaJSON(listaLivros_all, fileJson['bookL']);
                            atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
                            break;
                        else:
                            #renomear autor
                            name=listaLivrosAutor[listaLivros[n]];
                            
                            nName="";
                            while(nName==""):
                                nName=str(input('Qual o nome do autor?: '));
                            listaLivrosAutor[listaLivros[n]]=nName;

                            logs.append(f"{horaAtual()+" | "}Autor '{name}' foi renomeado para '{listaLivrosAutor[listaLivros[n]]}'.");
                            atualizaJSON(logs, fileJson['logsL']);
                            atualizaJSON(listaLivros_all, fileJson['bookL']);
                            break;
                except:
                    print('Posição do livro não encontrado.');
        case 2:
            i=0;
            while(True):    
                try:
                    n=int(input('Qual é a posição do usuário?\n'))-1;
                    if(n==-1):
                        break;
                    nUser=bool(input(f"usuário '{listaUsuarios[n]}' encontrado na posição {n+1}. Editar?('Qualquer valor' para sim/'Vazio' para não): "));
                    if(nUser):
                        keyName=listaUsuarios[n];
                        name="";
                        while(name==""):
                            name=str(input('Qual o nome do usuário?: '));
                            if(verificaExistencia(listaUsuarios, name)):
                                    print('O usuário já existe.');
                                    name="";
                        listaUsuarios[n]=name;
                        while(i<len(listaLivros)):
                            if(listaUsuariosLivros[listaLivros[i]]['usuario']==keyName):
                                listaUsuariosLivros[listaLivros[i]]['usuario']=listaUsuarios[n];
                            i=i+1;
                        
                        logs.append(f"{horaAtual()+" | "}Usuário '{keyName}' foi renomeado para '{listaUsuarios[n]}'. ");
                        atualizaJSON(logs, fileJson['logsL']);
                        atualizaJSON(listaUsuarios, fileJson['userL']);
                        atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
                        break;
                except:
                    print('Posição do usuário não encontrado.');
                
        case 3:
            nUser=False;
            while(True):
                try:
                    pBooks=int(input('Qual é a posição do livro?\n'))-1;
                    if(pBooks==-1):
                        break;
                    pBook=listaLivros[pBooks];
                    nUser=bool(input(f"Livro '{pBook}' encontrado com o usuário '{listaUsuariosLivros[pBook]['usuario']}'. Editar?('Qualquer valor' para sim/'Vazio' para não): "));
                except:
                    print('livro não encontrado.');
                if(nUser):
                    while(True):
                        try:
                            nameUser=str(input("Quem pede empréstado o livro?('Vazio' para ninguem): ")).upper();
                            if(nameUser==""):
                                listaUsuariosLivros[pBook]['usuario']=VAZIO;
                                listaUsuariosLivros[pBook]['data']=VAZIO;
                                logs.append(f"{horaAtual()+" | "}Livro '{listaLivros[pBooks]}' foi devolvido.");
                            else:
                                n=procuraItem(listaUsuarios, nameUser);
                                listaUsuariosLivros[pBook]['usuario']=listaUsuarios[n];
                                listaUsuariosLivros[pBook]['data']=str(dt.date.today().strftime("%d/%m/%Y"));
                                logs.append(f"{horaAtual()+" | "}Livro '{listaLivros[pBooks]}' foi emprestado para '{listaUsuariosLivros[pBook]['usuario']}'.");
                            break;
                        except:
                            print('Usuário não encontrado');
                    atualizaJSON(logs, fileJson['logsL']);
                    atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
                    break;
                

def excluir():
    match memoryInterface:
        case 1:
            while(True):
                try:
                    n=int(input('Qual é a posição do livro?\n'))-1;
                    if(n==-1):
                        break;
                    nLivro=bool(input(f"Livro {listaLivros[n]} encontrado na posição {n+1}. excluir?('Qualquer valor' para sim/'Vazio' para não): "));
                    if(nLivro):
                        logs.append(f"{horaAtual()+" | "}Livro '{listaLivros[n]}' foi excluido.");
                        listaUsuariosLivros.pop(listaLivros[n]);
                        listaLivrosAutor.pop(listaLivros[n]);
                        listaLivros.pop(n);

                        atualizaJSON(logs, fileJson['logsL']);
                        atualizaJSON(listaLivros_all, fileJson['bookL']);
                        atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
                        break;
                except:
                    print('Posição do livro não encontrado.');
        case 2:
            i=0;
            while(True):
                try:
                    n=int(input('Qual é a posição do usuário?\n'))-1;
                    if(n==-1):
                        break;
                    nUser=bool(input(f"Usuário '{listaUsuarios[n]}' encontrado na posição {n+1}. excluir?('Qualquer valor' para sim/'Vazio' para não): "));
                    if(nUser):
                        logs.append(f"{horaAtual()+" | "}Usuário '{listaUsuarios[n]}' foi excluido.");
                        keyName=[i for i, y in listaUsuariosLivros.items() if listaUsuarios[n]==y];
                        while(i<len(keyName)):
                            listaUsuariosLivros[keyName[i]]['usuario']=VAZIO;
                            i=i+1;
                        listaUsuarios.pop(n);

                        atualizaJSON(logs, fileJson['logsL']);
                        atualizaJSON(listaUsuarios, fileJson['userL']);
                        atualizaJSON(listaUsuariosLivros, fileJson['userBookL']);
                        break;
                except:
                    print('Posição do usuário não encontrado.');
    
def atualizaJSON(lista, fileName):
    with open(fileName, 'w', encoding='utf-8') as file:
        json.dump(lista, file, indent=4);

def procuraItem(lista, name= 'None'):
    UList=[i.upper() for i in lista];
    if(name!='None'):
        n=UList.index(name);
    else:
        return UList;
    return n;

def verificaExistencia(lista, nome: str):
    ULista=[i.upper() for i in lista];
    nome=nome.upper()
    for i in range(0,len(ULista)):
        if(ULista[i]==nome):
            return True;
    return False

def horaAtual():
    hora=(dt.datetime.today()).strftime("%d/%m/%Y - %H:%M:%S")
    return hora;

#============================

while True:
    if(showInterface==interface["MENU"]):
        geraInterfaceIncio();

    elif(showInterface==interface["LIVROS"]):
        geraPagina(listaLivros);
        geraInterfacePagina();

    elif(showInterface==interface["USUARIOS"]):
        geraPagina(listaUsuarios);
        geraInterfacePagina();
    
    elif(showInterface==interface['EMPRESTIMO_E_DEVOLUCOES']):
        geraPagina(listaLivros);
        geraEED();
    
    elif(showInterface==interface['LOGS']):
        geraLogs();
    
    elif(showInterface==interface['PROCURAR']):
        geraProcurar();

    elif(showInterface==interface["CADASTRAR"]):
        geraCadastrar();

    elif(showInterface==interface["GERENCIAR"]):
        geraGerenciar();


