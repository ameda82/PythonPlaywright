import  pytest

#@pytest.fixture(scope= "function")
@pytest.fixture(scope= "module")
def Prework():
    print("I setup browser instance")
    return  "pass"

@pytest.mark.smoke
def test_initialCheck(Prework):
    print("This is First test")
    assert Prework == "pass"

@pytest.mark.skip
def test_SecondCheck(PreSetupwork):
    print("This is Second test")
