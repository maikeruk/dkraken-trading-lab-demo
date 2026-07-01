from dataclasses import dataclass


@dataclass
class RiskConfig:
    max_position_eur: float = 100.0
    max_daily_loss_pct: float = 3.0
    max_trade_risk_pct: float = 1.0
    trading_mode: str = "paper"


def evaluate_trade(
    position_size_eur: float,
    expected_trade_risk_pct: float,
    current_daily_loss_pct: float,
    config: RiskConfig,
) -> tuple[bool, list[str]]:
    """
    Evaluate whether a demo trade passes simple risk gates.

    This is intentionally simplified for a public portfolio demo.
    It does not contain private strategy logic or real execution rules.
    """
    reasons = []

    if config.trading_mode != "paper":
        reasons.append("Demo repository only allows paper-trading mode.")

    if position_size_eur > config.max_position_eur:
        reasons.append(
            f"Position size {position_size_eur:.2f} EUR exceeds limit "
            f"of {config.max_position_eur:.2f} EUR."
        )

    if expected_trade_risk_pct > config.max_trade_risk_pct:
        reasons.append(
            f"Trade risk {expected_trade_risk_pct:.2f}% exceeds limit "
            f"of {config.max_trade_risk_pct:.2f}%."
        )

    if current_daily_loss_pct > config.max_daily_loss_pct:
        reasons.append(
            f"Daily loss {current_daily_loss_pct:.2f}% exceeds limit "
            f"of {config.max_daily_loss_pct:.2f}%."
        )

    return len(reasons) == 0, reasons


def main() -> None:
    config = RiskConfig()

    demo_trade = {
        "position_size_eur": 80.0,
        "expected_trade_risk_pct": 0.7,
        "current_daily_loss_pct": 1.2,
    }

    approved, reasons = evaluate_trade(**demo_trade, config=config)

    print("Dkraken Trading Lab — Demo Risk Rules")
    print("-------------------------------------")
    print(f"Trading mode: {config.trading_mode}")
    print(f"Demo trade approved: {approved}")

    if reasons:
        print("Reasons:")
        for reason in reasons:
            print(f"- {reason}")


if __name__ == "__main__":
    main()
