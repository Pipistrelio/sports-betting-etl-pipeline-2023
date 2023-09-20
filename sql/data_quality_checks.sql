-- Примеры простых проверок качества данных
SELECT COUNT(*) AS null_bet_ids FROM BETS WHERE BET_ID IS NULL;
SELECT COUNT(*) AS negative_amounts FROM BETS WHERE BET_AMOUNT < 0;
SELECT COUNT(*) AS dup_bet_ids FROM (
  SELECT BET_ID, COUNT(*) c FROM BETS GROUP BY BET_ID HAVING COUNT(*)>1
);
