from secrets import token_hex

class FuncService:

    def generate_pk(self) -> str:
        return token_hex(5)