import json
import re
import time
import ddddocr
import execjs
import requests


class xxt(object):

    def __init__(self):
        self.cookies = {
            'route': '5b2d0f0178496f9905a777a89b40fc27',
            'fid': '386',
            '_uid': '222164241',
            '_d': '1776085233794',
            'UID': '222164241',
            'vc3': 'N7mLYgJwoPmViQtU9uce%2F1VoA%2F9EhEIRYUf%2FTUhDCSPH8%2BNjeuixCVre5tDFFliHOQK7O8dUiEUGkq4SEzYbUktVyD35T7CtOIkjaBVYbeL%2B0a77KTMrWTNZ91zntREdwrjrv9sLr9kTCLsKi2pho5o0X%2F78uda%2F542wrMdu1JE%3Dcb448c42423aae5cbf952b4ef5e95610',
            'uf': '94ffe74515793f36e266e07430cdd2637a7998afdde635db51645e2b96d9ee5ed02b7dbaa89e33117ca7f705d5b535d15d984d23a7662dfb9b0594e13f4b452fa995cca83579031aa94b593de5d847e4500e5b50e7fd6c6160a524d218f637f5803567459b883d8cc982f1ce418cf8b494e9112f3808194b9a57947feeadfe0dfb77c071d4a483de4339a55e148b7f9eb9db9b2097fb87633f7e55a6b43826fad7e44931d54da762d5dbbaf387fc447f577a9aa095a87b2c',
            'cx_p_token': '2190d569facf89b1a054aee0ece45b5e',
            'p_auth_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIyMjIxNjQyNDEiLCJsb2dpblRpbWUiOjE3NzYwODUyMzM3OTUsImV4cCI6MTc3NjY5MDAzM30.nTBcwqtVPRwNyB3kVCAlfK0II22h34OpVlDso448nV4',
            'xxtenc': 'cfb8c025bfa1159f5087bea67e29e98e',
            'DSSTASH_LOG': 'C_38-UN_348-US_222164241-T_1776085233795',
            'source': 'num8',
        }

        self.headers = {
            'Accept': '*/*',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Connection': 'keep-alive',
            'Referer': 'https://v8.chaoxing.com/',
            'Sec-Fetch-Dest': 'script',
            'Sec-Fetch-Mode': 'no-cors',
            'Sec-Fetch-Site': 'same-site',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
            'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            # 'Cookie': 'route=5b2d0f0178496f9905a777a89b40fc27; fid=386; _uid=222164241; _d=1776085233794; UID=222164241; vc3=N7mLYgJwoPmViQtU9uce%2F1VoA%2F9EhEIRYUf%2FTUhDCSPH8%2BNjeuixCVre5tDFFliHOQK7O8dUiEUGkq4SEzYbUktVyD35T7CtOIkjaBVYbeL%2B0a77KTMrWTNZ91zntREdwrjrv9sLr9kTCLsKi2pho5o0X%2F78uda%2F542wrMdu1JE%3Dcb448c42423aae5cbf952b4ef5e95610; uf=94ffe74515793f36e266e07430cdd2637a7998afdde635db51645e2b96d9ee5ed02b7dbaa89e33117ca7f705d5b535d15d984d23a7662dfb9b0594e13f4b452fa995cca83579031aa94b593de5d847e4500e5b50e7fd6c6160a524d218f637f5803567459b883d8cc982f1ce418cf8b494e9112f3808194b9a57947feeadfe0dfb77c071d4a483de4339a55e148b7f9eb9db9b2097fb87633f7e55a6b43826fad7e44931d54da762d5dbbaf387fc447f577a9aa095a87b2c; cx_p_token=2190d569facf89b1a054aee0ece45b5e; p_auth_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIyMjIxNjQyNDEiLCJsb2dpblRpbWUiOjE3NzYwODUyMzM3OTUsImV4cCI6MTc3NjY5MDAzM30.nTBcwqtVPRwNyB3kVCAlfK0II22h34OpVlDso448nV4; xxtenc=cfb8c025bfa1159f5087bea67e29e98e; DSSTASH_LOG=C_38-UN_348-US_222164241-T_1776085233795; source=num8',
        }

    def get_vPath(self):
        url = "https://v8.chaoxing.com/"
        response = requests.get(url, headers=self.headers, cookies=self.cookies)
        vPath=re.findall(r"var vPath = '(.*?)';",response.text)[0]
        print('vPath:::',vPath)
        return vPath
    def get_params(self):
        with open("get_params.js", "r", encoding="UTF-8") as f:
            js_code = f.read()
            # 创建上下文
        ctx = execjs.compile(js_code)
        x_s = ctx.call("get_params")

        return x_s

    def get_url_data(self,params_data, url):

        time_zz=int(time.time() * 1000)
        params = {
            "callback": "cx_captcha_function",
            "captchaId": "qDG21VMg9qS5Rcok4cfpnHGnpf5LhcAv",
            "type": "slide",
            "version": "1.1.20",
            "captchaKey": params_data['captchaKey'],
            "token": params_data['token'],
            "referer": "https://v8.chaoxing.com/",
            "iv": params_data['iv'],
            "_": time_zz
        }
        response = requests.get(url, headers=self.headers, cookies=self.cookies, params=params)
        match = re.search(r'cx_captcha_function\((.*)\)', response.text)
        if match:
            json_str = match.group(1)  # 得到 {...}
            data = json.loads(json_str)  # 转为字典
        else:
            raise ValueError("未找到函数调用")
        token = data["token"]
        shade_image = data["imageVerificationVo"]["shadeImage"]
        # type_ = data["imageVerificationVo"]["type"]
        cutout_image = data["imageVerificationVo"]["cutoutImage"]
        print(f"token: {token}")
        # print(f"type: {type_}")
        print(f"shadeImage: {shade_image}")
        print(f"cutoutImage: {cutout_image}")

        return shade_image,cutout_image,token

    def url_b(self,shade_image):
        response = requests.get(shade_image, headers=self.headers, cookies=self.cookies)
        return  response.content

    def compute(self,shade_image_b,cutout_image_b):

        # 启用检测模式
        ocr = ddddocr.DdddOcr(show_ad=False,ocr=True,det=False)
        # 滑块匹配
        pos = ocr.slide_match( cutout_image_b,shade_image_b)
        distance = pos['target'][0]  # 获取需要滑动的 x 轴距离
        print(f"滑块需要滑动: {distance} 像素")
        return distance

    def transit(self,params_data,token,jl):
        time_zz = int(time.time() * 1000)
        params = {
            'callback': 'cx_captcha_function',
            'captchaId': 'qDG21VMg9qS5Rcok4cfpnHGnpf5LhcAv',
            'type': 'slide',
            'token': token,
            'textClickArr': f'[{{"x":{jl}}}]',
            'coordinate': '[]',
            'runEnv': '10',
            'version': '1.1.20',
            't': 'a',
            'iv': params_data['iv'],
            '_': time_zz,
        }
        response = requests.get('https://captcha.chaoxing.com/captcha/check/verification/result',
                                headers=self.headers, cookies=self.cookies, params=params)
        print(response.text)
        validate=re.findall(r'"{\\"validate\\":\\"(.*?)\\"}',response.text)[0]
        print(validate)
        return validate
    def log(self,validate,vpath):
        import requests
        cookies = {
            'fid': '386',
            '_uid': '222164241',
            '_d': '1776085233794',
            'UID': '222164241',
            'vc3': 'N7mLYgJwoPmViQtU9uce%2F1VoA%2F9EhEIRYUf%2FTUhDCSPH8%2BNjeuixCVre5tDFFliHOQK7O8dUiEUGkq4SEzYbUktVyD35T7CtOIkjaBVYbeL%2B0a77KTMrWTNZ91zntREdwrjrv9sLr9kTCLsKi2pho5o0X%2F78uda%2F542wrMdu1JE%3Dcb448c42423aae5cbf952b4ef5e95610',
            'uf': '94ffe74515793f36e266e07430cdd2637a7998afdde635db51645e2b96d9ee5ed02b7dbaa89e33117ca7f705d5b535d15d984d23a7662dfb9b0594e13f4b452fa995cca83579031aa94b593de5d847e4500e5b50e7fd6c6160a524d218f637f5803567459b883d8cc982f1ce418cf8b494e9112f3808194b9a57947feeadfe0dfb77c071d4a483de4339a55e148b7f9eb9db9b2097fb87633f7e55a6b43826fad7e44931d54da762d5dbbaf387fc447f577a9aa095a87b2c',
            'cx_p_token': '2190d569facf89b1a054aee0ece45b5e',
            'p_auth_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIyMjIxNjQyNDEiLCJsb2dpblRpbWUiOjE3NzYwODUyMzM3OTUsImV4cCI6MTc3NjY5MDAzM30.nTBcwqtVPRwNyB3kVCAlfK0II22h34OpVlDso448nV4',
            'xxtenc': 'cfb8c025bfa1159f5087bea67e29e98e',
            'DSSTASH_LOG': 'C_38-UN_348-US_222164241-T_1776085233795',
            'source': 'num8',
            'route': 'b5938984f1a22e89a614a5b706f8333e',
            'SESSIONID': 'ACBFBDA2509C5E53D91DE00D770AA6C6.v8',
        }
        headers = {
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Connection': 'keep-alive',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Origin': 'https://v8.chaoxing.com',
            'Referer': 'https://v8.chaoxing.com/',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
            'X-Requested-With': 'XMLHttpRequest',
            'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            # 'Cookie': 'fid=386; _uid=222164241; _d=1776085233794; UID=222164241; vc3=N7mLYgJwoPmViQtU9uce%2F1VoA%2F9EhEIRYUf%2FTUhDCSPH8%2BNjeuixCVre5tDFFliHOQK7O8dUiEUGkq4SEzYbUktVyD35T7CtOIkjaBVYbeL%2B0a77KTMrWTNZ91zntREdwrjrv9sLr9kTCLsKi2pho5o0X%2F78uda%2F542wrMdu1JE%3Dcb448c42423aae5cbf952b4ef5e95610; uf=94ffe74515793f36e266e07430cdd2637a7998afdde635db51645e2b96d9ee5ed02b7dbaa89e33117ca7f705d5b535d15d984d23a7662dfb9b0594e13f4b452fa995cca83579031aa94b593de5d847e4500e5b50e7fd6c6160a524d218f637f5803567459b883d8cc982f1ce418cf8b494e9112f3808194b9a57947feeadfe0dfb77c071d4a483de4339a55e148b7f9eb9db9b2097fb87633f7e55a6b43826fad7e44931d54da762d5dbbaf387fc447f577a9aa095a87b2c; cx_p_token=2190d569facf89b1a054aee0ece45b5e; p_auth_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIyMjIxNjQyNDEiLCJsb2dpblRpbWUiOjE3NzYwODUyMzM3OTUsImV4cCI6MTc3NjY5MDAzM30.nTBcwqtVPRwNyB3kVCAlfK0II22h34OpVlDso448nV4; xxtenc=cfb8c025bfa1159f5087bea67e29e98e; DSSTASH_LOG=C_38-UN_348-US_222164241-T_1776085233795; source=num8; route=b5938984f1a22e89a614a5b706f8333e; SESSIONID=ACBFBDA2509C5E53D91DE00D770AA6C6.v8',
        }

        data=f"uname=13574651213&pwd=y.mkolp123&referurl=https://v1.chaoxing.com/backSchool/toLogin?source=num8&validata={validate}"

        response = requests.post(
            f'https://v8.chaoxing.com/users/dologinV2/{vpath}',
            cookies=cookies,
            headers=headers,
            data=data,
        )
        print(response.text)
    def main(self):
        #获取vPath
        vpath=self.get_vPath()
        # 获取图片请求参数
        params_data = self.get_params()
        # 获取图片地址
        shade_image,cutout_image,token = self.get_url_data(params_data,"https://captcha.chaoxing.com/captcha/get/verification/image")
        #获取图片二进制
        shade_image_b=self.url_b(shade_image)
        cutout_image_b = self.url_b(cutout_image)
        #计算移动距离
        jl=self.compute(shade_image_b,cutout_image_b)
        #验证滑动通过，获取通过值validate
        validate=self.transit(params_data,token,jl)
        #登入账号
        self.log(validate,vpath)


if __name__ == '__main__':
    a = xxt()
    a.main()
