"""
program: tidbitwithgui.py
Author: Michael Guillen

Turns the TidBit credit plan from chapter 3 into a gui app.
Takes the purchase price and annual interest rate and shows
the payment schedule for the whole loan in a text area.
"""

from breezypythongui import EasyFrame


class TidbitGUI(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title="Tidbit Loan Scheduler")

        # input fields
        self.addLabel(text="Purchase Price", row=0, column=0)
        self.priceField = self.addFloatField(
            value=0.0,
            row=0,
            column=1
        )

        self.addLabel(text="Annual Interest Rate", row=1, column=0)
        self.rateField = self.addFloatField(
            value=0.0,
            row=1,
            column=1
        )

        self.addButton(
            text="Compute",
            row=2,
            column=0,
            columnspan=2,
            command=self.compute
        )

        # output area
        self.outputArea = self.addTextArea(
            text="",
            row=3,
            column=0,
            columnspan=2,
            width=90,
            height=21
        )

    def compute(self):
        prchPrc = self.priceField.getNumber()
        intRate = self.rateField.getNumber()
        downPymnt = 0.10
        mnthPrcRate = 0.05

        # down payment is 10% of the price, but the table
        # starts at the full price like the example
        downAmt = prchPrc * downPymnt
        bal = prchPrc
        prcPerMnth = prchPrc * mnthPrcRate

        if prcPerMnth <= 0:
            self.outputArea.setText("Enter a purchase price above 0.")
            return

        numMnths = round(bal / prcPerMnth)

        table = (
            f"{'Month':6s}"
            f"{'Starting Balance':>18s}"
            f"{'Interest to Pay':>18s}"
            f"{'Principal to Pay':>19s}"
            f"{'Payment':>10s}"
            f"{'Ending Balance':>17s}\n"
        )

        for curMnth in range(1, numMnths + 1):
            if bal < prcPerMnth:
                intrst = 0.00
                prncplPay = bal
                endPay = 0.00
            else:
                intrst = bal * (intRate / 12)
                prncplPay = prcPerMnth - intrst
                endPay = bal - prcPerMnth

            table += (
                f"{curMnth:<6d}"
                f"{bal:18.2f}"
                f"{intrst:18.2f}"
                f"{prncplPay:19.2f}"
                f"{prcPerMnth:10.2f}"
                f"{endPay:17.2f}\n"
            )
            bal = endPay

        self.outputArea.setText(table)


def main():
    TidbitGUI().mainloop()


if __name__ == "__main__":
    main()
