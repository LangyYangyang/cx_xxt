const CryptoJS = require("crypto-js");




function _0x11dbad() {
    // var _0x5c52a4 = _0x2e675c;
    for (var _0x55977e = [], _0x12474f ='0123456789abcdef', _0x33c6e8 = 0x0; _0x33c6e8 < 0x24; _0x33c6e8++)
        _0x55977e[_0x33c6e8] = _0x12474f['substr'](Math['floor'](0x10 * Math["random"]()), 0x1);
    return _0x55977e[0xe] = '4',
    _0x55977e[0x13] = _0x12474f["substr"](0x3 & _0x55977e[0x13] | 0x8, 0x1),
    _0x55977e[0x8] = _0x55977e[0xd] = _0x55977e[0x12] = _0x55977e[0x17] = '-',
    _0x55977e["join"]('');
}





function get_params() {

        const msTimestamp = Date.now().toString();


        //captchaKey
        captchaKey = CryptoJS.MD5(msTimestamp + _0x11dbad()).toString()
        console.log(captchaKey)


        //token
        //captchaId=_0x3fedba 固定值
        _0x3fedba="qDG21VMg9qS5Rcok4cfpnHGnpf5LhcAv"
        token =  CryptoJS.MD5(msTimestamp + _0x3fedba + "slide" + captchaKey).toString() + ':' + (parseInt(msTimestamp) + 0x493e0) || ''
        console.log(token)



        //iv
        iv= CryptoJS.MD5(_0x3fedba + "slide" + Date["now"]() + _0x11dbad()).toString()
        console.log(iv)


        return {
            captchaKey:captchaKey,
            token:token,
            iv:iv
        }
}


a=get_params()
console.log(a)