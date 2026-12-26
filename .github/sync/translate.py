"""Translate only new public text, entirely inside the hosted runner."""
import atexit
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import time
from urllib.request import Request, urlopen

RUNTIME='https://github.com/ggml-org/llama.cpp/releases/download/b13714/llama-b13714-bin-ubuntu-x64.tar.gz'
RUNTIME_SHA='bae7c0b5fb88203158e48c78875c14a8e80181492e216987e08e392c50e48add'
MODEL='https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF/resolve/265b2e615a7dc9b06c435dc878829ad99a512ba2/HY-MT1.5-1.8B-Q4_K_M.gguf'
MODEL_SHA='4383ac0c3c8e476de98ff979c2a3f069f8c4fb385e7860cf2d28da896cc477c7'
API='http://127.0.0.1:18953'


def download(url, file, checksum):
    subprocess.run(['curl','--fail','--silent','--show-error','--location','--retry','3',
                    '--max-time','270','-o',str(file),url],check=True)
    subprocess.run(['sha256sum','--check','--status'],input=f'{checksum}  {file}\n',text=True,check=True)


@lru_cache(maxsize=1)
def engine():
    tmp=TemporaryDirectory()
    atexit.register(tmp.cleanup)
    directory=Path(tmp.name)
    archive=directory/'runtime.tgz'
    weights=directory/'model.gguf'
    download(RUNTIME,archive,RUNTIME_SHA)
    download(MODEL,weights,MODEL_SHA)
    subprocess.run(['tar','-xzf',str(archive),'-C',tmp.name],check=True)
    exe=next(directory.rglob('llama-server'))
    process=subprocess.Popen([str(exe),'-m',str(weights),'--host','127.0.0.1','--port','18953',
                              '-c','4096','-np','1','-t','4','--no-warmup'],
                             env={'PATH':os.environ['PATH'],'LD_LIBRARY_PATH':str(exe.parent)},
                             cwd=directory,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    atexit.register(process.terminate)
    for _ in range(90):
        if process.poll() is not None:
            raise RuntimeError('The translation engine could not start')
        try:
            with urlopen(API+'/health',timeout=2) as response:
                if response.status==200:return process
        except OSError:
            time.sleep(1)
    raise RuntimeError('Translation engine health check timed out')


@lru_cache(maxsize=256)
def english(source):
    if not re.search('[一-鿿]',source):return source
    engine()
    prompt='将以下文本翻译为英语，注意只需要输出翻译后的结果，不要额外解释：\n\n'+source
    body={'messages':[{'role':'user','content':prompt}], 'temperature':0.0,'max_tokens':1100,'seed':42}
    req=Request(API+'/v1/chat/completions',json.dumps(body).encode(),{'Content-Type':'application/json'})
    with urlopen(req,timeout=180) as response:
        choice=json.load(response)['choices'][0]
    text=choice['message']['content'].strip()
    if (choice.get('finish_reason')!='stop' or not re.search('[a-zA-Z]',text)
        or len(text)>max(100,len(source)*10) or re.search(r'[一-鿿]|https?://|<\w+',text,re.I)
        or set(re.findall(r'\d{4}',source))!=set(re.findall(r'\d{4}',text))):
        raise ValueError('Translation check failed. Existing site preserved.')
    return text


if __name__=='__main__':
    result=english('大学生心理健康教育与心理测量')
    if not re.search(r'mental health',result,re.I):raise SystemExit('Unexpected translation in self-test')
    print('Translation smoke test:',result)
