<template>
  <v-snackbar-queue
    v-model="snackbarStore.queue"
    closable
    :color="STATUS_INDICATORS.INFO"
    data-test="snackbar"
    :timeout="5000"
  >
    <template #text="textData">
      <v-layout class="align-center">
        <v-icon
          class="mr-3"
          :icon="textData.item.icon"
          size="25"
        />
        <p class="my-0 text-body-large">{{ textData.item.text }}</p>
      </v-layout>
    </template>
  </v-snackbar-queue>
</template>

<script setup lang="ts">
import { STATUS_INDICATORS } from "@/constants";
import { useSnackbarStore } from "@/stores/snackbar";

const snackbarStore = useSnackbarStore();
</script>
