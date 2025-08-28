import os, sys
import time

def test(path='./src'):
    
    f = open("./mp3list.txt", 'w+',newline=None)
    print(len(os.listdir(path)))
    #f.write("{\"sum\":\"%d\",\n\"version\":\"%s\",\n\"alist\":[\n" %(len(os.listdir(path)), ver))
    ncount=0
    mp3dict=[]
    for filename in os.listdir(path):
        srcname=os.path.join(path,filename)
        dirname=os.path.basename(path) 
        print("{\"name\":\"%s\",\"len\":\"%s\"}," %(filename,os.path.getsize(srcname)))
        if 0==ncount:
            f.write("{\"%s\",\"%s\",\"%s\",\"%s\"}" %("EMAF_N_",filename,os.path.splitext(filename)[0],os.path.getsize(srcname)))
        else:
            f.write(",\n{\"%s\",\"%s\",\"%s\",\"%s\"}" %("EMAF_N_",filename,os.path.splitext(filename)[0],os.path.getsize(srcname)))

        ncount+=1

    f.write("\n]}")
    f.close()

def test2(path='./src'):

    print(len(os.listdir(path)))

    ncount=0
    mp3dict=[]
    for filename in os.listdir(path):
        srcname=os.path.join(path,filename)
        dirname=os.path.basename(path) 
        #print("{\"name\":\"%s\",\"len\":\"%s\"}," %(filename,os.path.getsize(srcname)))
        mdict={
            'pre':"EMAFN_",
            'name':filename,
            'newname':"",
            'text':os.path.splitext(filename)[0],
            'len':str(os.path.getsize(srcname))
        }
        if check_contain_chinese(filename):
            mdict['newname']=get_acronym(os.path.splitext(filename)[0])+os.path.splitext(filename)[-1]
            mdict['pre']="EMAFN_"+get_acronym(os.path.splitext(filename)[0])
        else:
            mdict['newname']=filename
            mdict['pre']="EMAFN_"+os.path.splitext(filename)[0].upper()
        namelen=len(mdict['newname'])
        if  namelen>12:
            mdict['newname']=mdict['newname'][0:2]+mdict['newname'][namelen-10:]
        mp3dict.append(mdict)
        cmdstr="cp %s/%s res/%s" %(path,filename,mdict['newname'])
        os.system(cmdstr)
        ncount+=1
    #print(mp3dict)
    return mp3dict
from pypinyin import pinyin, lazy_pinyin
def get_acronym(str_data):
    """
    获取字符串的首字母
    :param str_data: 字符串
    :return: 字符串
    """
    pylist=lazy_pinyin(str_data)
    if len(pylist)>1:
        szm="".join([i[0][0] for i in pylist]).upper()
    else:
        szm=pylist[0].upper()      
    return szm
def check_contain_chinese(check_str):
    #print(check_str)
    for ch in check_str:
        #print(ch)
        if u'\u4e00' <= ch <= u'\u9fff':
            return True
        else:
            continue
    
    return False
def find_file(path):
    # 格式化成2016-03-20 11:45:39形式
    ver = time.strftime("%Y%m%d01", time.localtime())
   
    f = open("./alist.txt", 'w+',newline=None)
    print(len(os.listdir(path)))
    f.write("{\"sum\":\"%d\",\n\"version\":\"%s\",\n\"alist\":[\n" %(len(os.listdir(path)), ver))
    ncount=0
    for filename in os.listdir(path):
        srcname=os.path.join(path,filename)
        dirname=os.path.basename(path) 
        print("{\"name\":\"%s\",\"len\":\"%s\"}," %(filename,os.path.getsize(srcname)))
        if 0==ncount:
            f.write("{\"name\":\"%s\",\"len\":\"%s\"}" %(filename,os.path.getsize(srcname)))
        else:
            f.write(",\n{\"name\":\"%s\",\"len\":\"%s\"}" %(filename,os.path.getsize(srcname)))

        ncount+=1
    
    f.write("\n]}")
    f.close()       

def MT_changeFilename(path='./src'):
    #f = open("./mp3list.txt", 'w+',newline=None)
    print(len(os.listdir(path)))

    ncount=0
    mp3dict=[]
    nOffset=0
    for filename in os.listdir(path):
        srcname=os.path.join(path,filename)
        dirname=os.path.basename(path) 
        #print("{\"name\":\"%s\",\"len\":\"%s\"}," %(filename,os.path.getsize(srcname)))
        mdict={
            'pre':"EMAFN_",
            'name':filename,
            'newname':"",
            'text':os.path.splitext(filename)[0],
            'len':str(os.path.getsize(srcname))
        }
        if check_contain_chinese(filename):
            mdict['newname']=get_acronym(os.path.splitext(filename)[0])+os.path.splitext(filename)[-1]
            mdict['pre']="EMAFN_"+get_acronym(os.path.splitext(filename)[0])
        else:
            mdict['newname']=filename
            mdict['pre']="EMAFN_"+os.path.splitext(filename)[0].upper()
        namelen=len(mdict['newname'])
        if  namelen>12:
            mdict['newname']=mdict['newname'][0:2]+mdict['newname'][namelen-10:]
        mp3dict.append(mdict)
        cmdstr="cp %s/%s res/%s" %(path,filename,mdict['newname'])
        os.system(cmdstr)
        
        #print("{\"name\":\"%s\",\"vioce\":\"%s\",\"offset\":\"%d\",\"len\":\"%s\"}," %(mdict['newname'],os.path.splitext(filename)[0],nOffset,os.path.getsize(srcname)))
        print("{%s,\"%s\",\"%s\",%d}," %(mdict['pre'],mdict['newname'],os.path.splitext(filename)[0],os.path.getsize(srcname)))
        
        ncount+=1
        nOffset+=os.path.getsize(srcname)
    #print(mp3dict)
    #return mp3dict

def appendFile(path, buf):
    fo = open(path, "ab+")
    #print ("文件名为: ", fo.name)
    fo.write(buf)
    #print ("读取的字符串: %s" % (line))
    # 关闭文件
    fo.close()
def getFileBuf(path):
    fo = open(path, "rb")
    #print ("文件名为: ", fo.name)
    line = fo.read()
    #print ("读取的字符串: %s" % (line))
    # 关闭文件
    fo.close()
    return line


def getFileInfo(path):
    fileInfo={
        'name':path.split('/')[-1],
        'size':os.path.getsize(path),
        'hexbuf':getFileBuf(path)
    }
    
    return fileInfo
def packNewBin():
    binname="./nvoice.bin"
    if os.path.exists(binname):
        os.remove(binname)
    listlen=os.path.getsize("alist.txt")
    buf=getFileBuf("alist.txt")
    appendFile(binname,buf)
    buf2=bytes(20*1024-listlen)
    appendFile(binname,buf2)
    buf3=getFileBuf("voice.bin")
    appendFile(binname,buf3)

def getVersion():
    f=open("version.txt",mode="r",encoding='utf-8',newline=None)
    buf=f.read()
    f.close()
    print(buf.strip())
    return buf.strip()

def packAlist():
    f=open("t.txt",mode="r",encoding='utf-8',newline=None)
    buf=f.readlines()
    f.close()
    ver=getVersion()
    listname="./alist.txt"
    if os.path.exists(listname):
        os.remove(listname)
    fo = open(listname, "w+")
    #print ("文件名为: ", fo.name)
    header="{\"sum\":\"%d\",\n\"version\":\"%s\",\n\"alist\":[\n" % (len(buf),ver)
    fo.write(header)
    #print ("读取的字符串: %s" % (line))


    nCount=0
    newline=""
    offset=20*1024
    for linestr in buf:
        linestr=linestr.replace('\n','')
        [fval,fname]=linestr.split(',')
        #print("./src2/"+fname)
        fileinfo=getFileInfo("./src4/"+fname)
        print("{\"name\":\"%s\",\"offset\":\"%d\",\"len\":\"%d\"}," %(fileinfo['name'],offset,fileinfo['size']))
        if nCount==0:
            newline+="{\"name\":\"%s\",\"offset\":\"%d\",\"len\":\"%d\"}" %(fileinfo['name'],offset,fileinfo['size'])
        else:
            newline+=",\n{\"name\":\"%s\",\"offset\":\"%d\",\"len\":\"%d\"}" %(fileinfo['name'],offset,fileinfo['size'])
        offset+=fileinfo['size']
        nCount+=1

    fo.write(newline)

    end="\n]}"
    fo.write(end)

    # 关闭文件
    fo.close()

def packBin():
    f=open("t.txt",mode="r",encoding='utf-8',newline=None)
    buf=f.readlines()
    f.close()
    binname="./voice.bin"
    if os.path.exists(binname):
        os.remove(binname)

    offset=20*1024
    for linestr in buf:
        linestr=linestr.replace('\n','')
        [fval,fname]=linestr.split(',')
        #print("./src2/"+fname)
        fileinfo=getFileInfo("./src4/"+fname)
        print("{\"name\":\"%s\",\"offset\":\"%d\",\"len\":\"%d\"}," %(fileinfo['name'],offset,fileinfo['size']))
        offset+=fileinfo['size']
        appendFile(binname,fileinfo['hexbuf'])

def packStruct():
    for linestr in buf:
        linestr=linestr.replace('\n','')
        [fval,fname]=linestr.split(',')
        if check_contain_chinese(fval):            
            pre="EMAFN_"+get_acronym(fval)
        else:
            pre="EMAFN_"+fval.upper()
        print("{%s,\t\t\"%s\",\t\t\"%s\",\t\t%d,%d}," %(pre, fname, fval,0,0))
    #print("%s," %(pre))

def logobinToSt(filename="custom_logo"):
    f=open(filename,mode="rb",newline=None)
    buf=f.read()
    f.close()
    print("size:%d" %(len(buf)))
    for i in range(len(buf)):
        print("0x%02X,"% (buf[i]), end="")
        if i%16==15:
            print(" ")

overticks=0x69CBEF80
timeticks = int(time.time())

#print(overticks,timeticks)
if timeticks<overticks:
    #res=dump_file('./src')
    packAlist()
    packBin()
    packNewBin()
else:
    print("file error!!!")
