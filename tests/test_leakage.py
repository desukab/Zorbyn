from datetime import datetime,timezone
import pytest
from zorbyn.evaluation.leakage import assert_no_future_data
class O:
    def __init__(self,d):self.observed_at=d
def test_reject_future():
    z=timezone.utc
    with pytest.raises(ValueError): assert_no_future_data(datetime(2024,1,1,tzinfo=z),[O(datetime(2024,2,1,tzinfo=z))])
