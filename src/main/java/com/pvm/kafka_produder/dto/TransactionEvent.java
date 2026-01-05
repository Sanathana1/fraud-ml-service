package com.pvm.kafka_produder.dto;

public class TransactionEvent {
    private String transaction_id;
    private double amount;
    private double time;

    private double v1;
    private double v2;
    private double v3;
    private double v4;
    private double v5;
    private double v6;
    private double v7;
    private double v8;
    private double v9;
    private double v10;

    public TransactionEvent() {}

    public String getTransaction_id() {
        return transaction_id;
    }

    public void setTransaction_id(String transaction_id) {
        this.transaction_id = transaction_id;
    }

    public double getAmount() {
        return amount;
    }

    public void setAmount(double amount) {
        this.amount = amount;
    }

    public double getTime() {
        return time;
    }

    public void setTime(double time) {
        this.time = time;
    }

    public double getV1() { return v1; }
    public void setV1(double v1) { this.v1 = v1; }

    public double getV2() { return v2; }
    public void setV2(double v2) { this.v2 = v2; }

    public double getV3() { return v3; }
    public void setV3(double v3) { this.v3 = v3; }

    public double getV4() { return v4; }
    public void setV4(double v4) { this.v4 = v4; }

    public double getV5() { return v5; }
    public void setV5(double v5) { this.v5 = v5; }

    public double getV6() { return v6; }
    public void setV6(double v6) { this.v6 = v6; }

    public double getV7() { return v7; }
    public void setV7(double v7) { this.v7 = v7; }

    public double getV8() { return v8; }
    public void setV8(double v8) { this.v8 = v8; }

    public double getV9() { return v9; }
    public void setV9(double v9) { this.v9 = v9; }

    public double getV10() { return v10; }
    public void setV10(double v10) { this.v10 = v10; }
}
