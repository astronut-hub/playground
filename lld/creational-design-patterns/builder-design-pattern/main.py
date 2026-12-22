# too many parameters to accept -> resulting in a messy constrcutor and unomfortable argument passing
class Patient:
    name: str = None
    email: str = None
    phone: int = None
    age: int = None
    gender: str = None
    height: float = None
    weight: float = None

    @property
    def info(self) -> str:
        result: str = ""
        if self.name:
            result += self.name + " "

        if self.email:
            result += self.email + " "

        if self.age:
            result += str(self.age) + " "

        return result


class PatientBuilder:
    def __init__(self):
        self._patient = Patient()

    def set_name(self, name: str) -> PatientBuilder:
        self._patient.name = name
        return self

    def set_email(self, email: str) -> PatientBuilder:
        self._patient.email = email
        return self

    def set_phone(self, phone: int) -> PatientBuilder:
        self._patient.phone = phone
        return self

    def set_age(self, age: int) -> PatientBuilder:
        self._patient.age = age
        return self

    def set_gender(self, gender: str) -> PatientBuilder:
        self._patient.gender = gender
        return self

    def set_height(self, height: float) -> PatientBuilder:
        self._patient.height = height
        return self

    def set_weight(self, weight: float) -> PatientBuilder:
        self._patient.weight = weight
        return self

    def patient(self) -> Patient:
        return self._patient


def main() -> None:
    #This is known as method chaining
    patient = PatientBuilder().set_name("Anurag").set_age(23).set_email("anuragsamal123@gmail.com").patient()
    
    print(patient.info)

if __name__ == "__main__":
    main()