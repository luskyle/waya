import base64

def Encrpyt(text:str) -> str:
    btext = bytes(text, encoding='utf-8')
    result = base64.b64encode(btext).decode('utf-8')
    return result.replace('/', '@')

def Decrpyt(text:str) -> str:
    strText = text.replace('@', '/')
    return base64.b64decode(f'{strText}').decode('utf-8')


print(Encrpyt('.\\Output\\X86TestDll.dll'))
print(Decrpyt('LlxPdXRwdXRcWDg2VGVzdERsbC5kbGw='))