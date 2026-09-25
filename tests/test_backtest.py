from zorbyn.investment.backtest import BacktestCase,evaluate

def test_backtest_metrics():
    result=evaluate([BacktestCase("2022-01",0.8,1.0,{}),BacktestCase("2023-01",0.2,0.0,{})]); assert result.cases==2; assert result.mae==0.2; assert result.rmse==0.2
