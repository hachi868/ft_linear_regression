#!/usr/bin/env python3
"""
Predict car price based on mileage using trained linear regression model.
"""

import json
import os


def load_model(filename='model.json'):
    """Load model parameters from file."""
    # TODO: model.jsonが存在しない場合は theta0=0, theta1=0 を返す
    # TODO: 存在する場合はJSONファイルを読み込んでtheta0, theta1を返す
    pass


def estimate_price(mileage, theta0, theta1):
    """Estimate price using linear hypothesis."""
    # TODO: estimatePrice(mileage) = θ0 + (θ1 * mileage) を実装
    pass


def main():
    """Main prediction function."""
    # TODO: load_model()でモデルを読み込む
    # TODO: ユーザーからマイレージを入力として受け取る
    # TODO: estimate_price()で価格を計算
    # TODO: 結果を表示
    pass


if __name__ == '__main__':
    main()
