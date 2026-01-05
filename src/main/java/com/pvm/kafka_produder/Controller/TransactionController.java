package com.pvm.kafka_produder.Controller;


import com.pvm.kafka_produder.dto.TransactionEvent;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.UUID;

@RestController
@RequestMapping("/transactions")
public class TransactionController {

    private final KafkaTemplate<String, Object> kafkaTemplate;
    private static final String TOPIC = "transaction-created";

    public TransactionController(KafkaTemplate<String, Object> kafkaTemplate) {
        this.kafkaTemplate = kafkaTemplate;
    }

    @PostMapping
    public String createTransaction(@RequestBody TransactionEvent event) {
        if (event.getTransaction_id() == null) {
            event.setTransaction_id(UUID.randomUUID().toString());
        }

        kafkaTemplate.send(TOPIC, event.getTransaction_id(), event);
        return "Transaction accepted: " + event.getTransaction_id();
    }
}
