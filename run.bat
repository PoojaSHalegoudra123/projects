@echo off
mkdir bin
javac -cp "lib/*" -d bin src/com/bank/model/*.java src/com/bank/dao/*.java src/com/bank/server/*.java
java -cp "bin;lib/*" com.bank.server.BankingServer
pause